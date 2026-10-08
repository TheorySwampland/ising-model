# A complex-field transfer certificate from a finite free source

Ising 3.3.9, batch 2. Date: 2026-10-09, Asia/Shanghai. This note returns the real boundary comparison to the Lee--Yang mechanism. It gives a finite sufficient certificate for transferring finite free zeros to the prescribed infinite critical free state. It does not supply a uniform positive amplitude along growing source scales.

## 1. The complex estimate has a separate coefficient input

Use exactly the source-enclosing setup of [boundary-moment-transfer.md](boundary-moment-transfer.md): \(w\ge0\) is nonzero and finitely supported, \(A\) contains its entire support, and all couplings are the original critical couplings. Write

\[
L(z)=E_{\mu_c}e^{zM},\qquad
L_{\mathrm f}(z)=E_A^{\mathrm f}e^{zM},\qquad
v=E_A^{\mathrm f}M^2,\quad
B=E_A^+M,\quad
V=E_{\mu_c}M^2.
\tag{CB1}
\]

Both entire functions are even. Their even-moment differences are nonnegative by MT9, which separately uses zero-field GKS and the nonnegative source coefficients:

\[
\Delta\mu_{2j}=E_{\mu_c}M^{2j}-E_A^{\mathrm f}M^{2j}\ge0.
\tag{CB2}
\]

Consequently, absolute convergence of the two entire Taylor series gives, for every complex \(z\),

\[
\begin{aligned}
|L(z)-L_{\mathrm f}(z)|
&\le\sum_{j\ge1}\frac{\Delta\mu_{2j}|z|^{2j}}{(2j)!}\\
&=L(|z|)-L_{\mathrm f}(|z|)\\
&\le e^{v|z|^2/2}\{\cosh(B|z|)-1\}\\
&\le \frac{B^2|z|^2}{2}
\exp\!\left(\frac{v+B^2}{2}|z|^2\right).
\end{aligned}
\tag{CB3}
\]

The last two lines are the real estimate MT12 evaluated at \(|z|\). The real comparison alone would not permit this conclusion; CB2 is essential. No inequality between complex logarithms is asserted. In particular, \(L_{\mathrm f}\) can vanish at precisely the point being studied.

Normalize by the **finite free variance**, not by the unknown \(V\):

\[
F(\zeta)=L(\zeta/\sqrt v),\qquad
f(\zeta)=L_{\mathrm f}(\zeta/\sqrt v),\qquad
\varepsilon=B^2/v,\qquad q=V/v\in[1,1+\varepsilon].
\tag{CB4}
\]

The entire comparison becomes

\[
\boxed{
|F(\zeta)-f(\zeta)|
\le E_\varepsilon(|\zeta|)
:=e^{|\zeta|^2/2}
\{\cosh(\sqrt\varepsilon\,|\zeta|)-1\}
\le
\frac{\varepsilon|\zeta|^2}{2}
e^{(1+\varepsilon)|\zeta|^2/2}.
}
\tag{CB5}
\]

Either error bound may be used. Both increase with \(|\zeta|\).

## 2. The finite contour certificate

Choose \(y_0>0\), \(0<\rho<y_0\), and let

\[
\mathcal D=\{\zeta:|\zeta-i y_0|<\rho\},\qquad
\Gamma=\partial\mathcal D,\qquad S=y_0+\rho.
\tag{CB6}
\]

Suppose finite free calculations provide the following two certified inputs:

1. \(f\) has \(m\ge1\) zeros in \(\mathcal D\), counted with multiplicity.
2. On the whole contour, \(|f(\zeta)|\ge d_*>0\), with

\[
\boxed{
d_*>
\frac{\varepsilon S^2}{2}
e^{(1+\varepsilon)S^2/2}.
}
\tag{CB7}
\]

The weaker requirement \(d_*>E_\varepsilon(S)\) from the first bound in CB5 also suffices and can be preferable in an actual computation. The center need not itself be an exact zero; the integer count is the required input.

By CB5, \(|F-f|<|f|\) on \(\Gamma\). Rouché's theorem gives exactly \(m\) zeros of \(F\) inside the same disk. A primary reference for the theorem and the counting-multiplicity convention is [NIST DLMF, Section 1.10(iv)](https://dlmf.nist.gov/1.10#iv). Equivalently, the strict contour inequality keeps the functions \(f+s(F-f)\), \(0\le s\le1\), nonzero on \(\Gamma\); their winding number is constant.

The actual positive-source Lee--Yang property puts these zeros on the imaginary axis. Since \(\rho<y_0\), all of them lie on its positive half:

\[
\zeta_j=i s_j,\qquad y_0-\rho<s_j<y_0+\rho=S.
\tag{CB8}
\]

For clarity about the constant, list the positive raw imaginary zeros of \(L\) as \(i y_j\), with multiplicity, and put \(r_j=y_j^{-2}\). The bounded-source canonical product adopted and checked in [review-real-response.md](review-real-response.md) gives

\[
\sum_jr_j=V/2,\qquad
K=\frac{12}{V^2}\sum_jr_j^2.
\tag{CB9}
\]

Each zero in CB8 corresponds to \(y_j=s_j/\sqrt v\), hence contributes at least \(v^2/S^4\) to the sum. Therefore

\[
\boxed{
K_{\mu_c}\ge
\frac{12m}{S^4q^2}
\ge
\frac{12m}{S^4(1+\varepsilon)^2}.
}
\tag{CB10}
\]

In particular, one certified zero gives the stated bound with \(m=1\). A multiple zero is counted with its full multiplicity. No simplicity, zero monotonicity under adding bonds, or comparison of fourth cumulants is used.

The earlier first-zero implication in [zero-mechanism.md](../msg/zero-mechanism.md) used the other canonical inequality,
\(K\le6/R_1^2\), where \(R_1=\sqrt V\,y_1\).
The two directions are consistent:

\[
\frac{12}{R_1^4}\le K\le\frac6{R_1^2}.
\tag{CB11}
\]

CB10 uses the left inequality and the finite contour count. Reversing the right inequality would give an invalid lower bound.

## 3. A reviewable contour minimum and zero count

Every value in the finite function \(f(\zeta)=E_A^{\mathrm f}e^{\zeta X}\), \(X=M/\sqrt v\), is a finite partition-function quantity. The finite free source satisfies
\(EX^2=1\), \(EX^4\le3\), and
\(Ee^{uX}\le e^{u^2/2}\) for real \(u\). Thus Cauchy--Schwarz gives

\[
|f'(\zeta)|\le
(EX^2)^{1/2}(Ee^{2(\operatorname{Re}\zeta)X})^{1/2}
\le e^{(\operatorname{Re}\zeta)^2},
\]
\[
|f''(\zeta)|\le
(EX^4)^{1/2}(Ee^{2(\operatorname{Re}\zeta)X})^{1/2}
\le\sqrt3\,e^{(\operatorname{Re}\zeta)^2}.
\tag{CB12}
\]

For an integer \(n\ge1\), take circle nodes
\(\zeta_k=i y_0+\rho e^{2\pi i k/n}\).
If finite interval evaluation supplies \(a_k\le|f(\zeta_k)|\), then every point of the circle is within angular distance \(\pi/n\) of one node. Since
\(|\partial_\theta f(i y_0+\rho e^{i\theta})|
\le\rho e^{\rho^2}\),

\[
\boxed{
\min_{\Gamma}|f|
\ge \min_{0\le k<n}a_k
-\frac{\pi\rho e^{\rho^2}}{n}.
}
\tag{CB13}
\]

This is one explicit rigorous way to supply \(d_*\). Floating-point samples without the arc error and evaluation enclosure do not certify the minimum.

The zero count is also finite and reviewable. Once a contour lower bound \(d_*>0\) is known, the argument principle gives

\[
m=\frac1{2\pi}\int_0^{2\pi}
\frac{\rho e^{i\theta}f'(i y_0+\rho e^{i\theta})}
{f(i y_0+\rho e^{i\theta})}\,d\theta.
\tag{CB14}
\]

The integral is a nonnegative integer because \(f\) is entire. Set
\(D_1=e^{\rho^2}\), \(D_2=\sqrt3e^{\rho^2}\). The derivative of its integrand has absolute value at most

\[
J_*=
\frac{\rho D_1}{d_*}
+\rho^2\left(\frac{D_2}{d_*}+\frac{D_1^2}{d_*^2}\right).
\tag{CB15}
\]

Therefore its uniform \(n\)-point average differs from the integral average by at most \(\pi J_*/n\); the finite interval errors at the sampled values must also be added. A rigorous enclosure of the real part lying strictly between \(m-1/2\) and \(m+1/2\), for a known integer \(m\ge1\), certifies that count. The enclosure must contain the actual integral; an approximate winding or a visually isolated zero is not sufficient.

These bounds are deliberately simple. Better interval quadrature or explicit finite partition-polynomial factorization may replace them, provided the contour nonvanishing and the positive integer count remain certified.

## 4. The simpler negative-characteristic certificate

On the imaginary axis, \(f(it)\) and \(F(it)\) are real. If a finite free evaluation at some \(t>0\) proves

\[
\boxed{
f(it)+
\frac{\varepsilon t^2}{2}
e^{(1+\varepsilon)t^2/2}<0,
}
\tag{CB16}
\]

then \(F(it)<0\), whereas \(F(0)=1\). Continuity supplies an actual imaginary zero between \(0\) and \(it\). Thus

\[
\boxed{
K_{\mu_c}\ge\frac{12}{t^4(1+\varepsilon)^2}.
}
\tag{CB17}
\]

The sharper error \(E_\varepsilon(t)\) can again replace the displayed envelope. Only a one-sided rigorous upper enclosure of the finite characteristic value is needed.

This sign test need not detect an even-multiplicity zero. For example, two independent equal-weight spins, normalized to variance one, have
\[
f(\zeta)=\cosh(\zeta/\sqrt2)^2,\qquad
f(it)=\cos(t/\sqrt2)^2\ge0.
\]
Their first positive zero is double, so no negative characteristic value appears. A contour enclosing it still has a positive integer zero count. This example explains the scope of CB16; it is not an additional numerical test or a claim about the critical lattice.

## 5. A critical-coupling enclosure can be used without a guessed decimal

The ideal notation above uses the finite variance \(v\) at exactly \(\beta_c\). For a genuinely finite certificate with only a rigorous interval
\(0\le\beta_-\le\beta_c\le\beta_+\), it is convenient to fix an independently specified positive scale \(v_0\), such as a proved positive lower bound on \(E_{A,\beta_-}^{\mathrm f}M^2\). Define

\[
v_+=E_{A,\beta_+}^{\mathrm f}M^2,\qquad
B_+=E_{A,\beta_+}^+M,\qquad
\alpha_+=v_+/v_0,\qquad
\varepsilon_+=B_+^2/v_0.
\tag{CB18}
\]

Upper numerical enclosures may replace \(v_+,B_+\). Zero-field and plus-boundary GKS imply
\[
V\le v_++B_+^2.
\]

Now use \(f_\beta(\zeta)=E_{A,\beta}^{\mathrm f}e^{\zeta M/\sqrt{v_0}}\). Supply a contour minimum uniformly over
\(\beta\in[\beta_-,\beta_+]\), together with a positive zero count at one specified coupling in that interval. Continuity in \(\beta\) and the uniform absence of contour zeros make that count constant throughout the interval, including at \(\beta_c\).

The sufficient contour error is

\[
\frac{\varepsilon_+S^2}{2}
e^{(\alpha_++\varepsilon_+)S^2/2},
\tag{CB19}
\]

and the resulting actual-model certificate is

\[
\boxed{
K_{\mu_c}\ge
\frac{12m}{S^4(\alpha_++\varepsilon_+)^2}.
}
\tag{CB20}
\]

For the contour calculation, CB12 is replaced uniformly by
\[
|f_\beta'|\le\sqrt{\alpha_+}\,e^{\alpha_+\rho^2},
\qquad
|f_\beta''|\le\sqrt3\,\alpha_+e^{\alpha_+\rho^2}.
\]
Finite interval evaluation over the coupling interval and these arc bounds therefore give one concrete route to the required inputs. A negative-characteristic certificate similarly requires an upper bound uniform over the coupling interval.

No usable critical-coupling interval and growing-domain contour family are constructed in this note. This paragraph specifies the data needed for a reviewed application and prevents approximate critical input from being silently treated as exact.

## 6. Scale obligation and provenance

All comparisons fix \(w,A,z\), establish the finite outer free-box statement, and then take the prescribed infinite free-volume limit. Boundedness of \(M\) makes that limit locally uniform for the entire functions. The source scale is varied afterward.

For each fixed source, critical continuity permits source-enclosing boxes so deep that \(B^2/v\) is arbitrarily small, as proved in the preceding moment-transfer note. This does not keep the relevant zero radius \(S\), contour minimum, or required box depth controlled as the source grows.

A scale-uniform consequence of CB10 would require actual finite certificates on the same source-enclosing domains with, for example,

\[
S_N\le S_*<\infty,\qquad
\varepsilon_N\le\varepsilon_*<\infty,\qquad
\min_{\Gamma_N}|f_N|>E_{\varepsilon_N}(S_N),
\qquad m_N\ge1.
\tag{CB21}
\]

The inequality must have rigorous finite margins. Then
\(K_N\ge12/[S_*^4(1+\varepsilon_*)^2]\).
If the intended conclusion is full-mesh non-Gaussianity, the certificates or a separately established common field limit must have the corresponding mesh quantifiers. A selected subsequence alone is not the full original target.

The new mechanism is the finite-to-original transfer with the explicit boundary error CB5. The proof does not assume an original normalized-zero bound, and does not claim that finite existence of a zero supplies its uniform scale control. Fixed pure-power normalization, full field and mixed-moment convergence, OS/clustering, and complete conformal covariance remain unproved.

The full MT9--MT12 proof was read before this derivation. The prior zero-mechanism handoff and the product normalization in its independent review were checked, including the distinct constants in CB11. No additional computational test was needed: CB3 is a coefficientwise absolute-value estimate, the zero transfer is a strict contour argument, and every constant used in the finite quadrature recipe is proved above.
