# Gaussian regular variation, pointwise comparison, and the squared convolution budget

Research date: 2026-10-06. Model: the prescribed free-box critical nearest-neighbor Ising state on \(\mathbb Z^3\). This note proves a conditional two-point estimate for the complete Gaussian source. It uses the already proved radial-mass limit in the frozen GM manuscript and the retained native-path capacity inequality. It contains no numerical test, pointwise amplitude limit, or new assumption about rotational invariance.

## Hypothesis and conclusion

Set
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=E(w_N\cdot\sigma)^2,\qquad
H_N=\sum_xG(x)e^{-|x|^2/(4N^2)}.
\]
Assume Gaussian variance regular variation
\[
\frac{V_{\lambda N}}{V_N}\longrightarrow\lambda^{3+\alpha}
\quad\text{for every fixed }\lambda>0,
\qquad \frac32\le\alpha<2.
\tag{SC1}
\]
All widths are real. Put
\[
p=3-\alpha\in(1,3/2],\qquad
L(N)=H_N/N^\alpha,\qquad
\ell_N(x)=\frac{(G w_N)(x)}{\sqrt{V_N}},
\]
\[
T_N=\sum_xG(x)^2\ell_N(x)^2,\qquad
B_N=3-E\left(\frac{w_N\cdot\sigma}{\sqrt{V_N}}\right)^4.
\tag{SC2}
\]
The letter \(T_N\) here denotes only the squared convolution sum, not the folded three-port mass.

Then \(L\) is positive and slowly varying. There are finite positive comparison constants such that
\[
q(n)=G(ne_1)\asymp H_n/n^3,
\qquad
G(x)\asymp(1+|x|)^{-p}L(1+|x|).
\tag{SC3}
\]
These are two-sided bounds, uniform in the lattice direction. No limit for \(q(n)n^p/L(n)\) or \(G(x)|x|^p/L(|x|)\) is asserted.

For \(1<p<3/2\),
\[
\boxed{T_N\le C N^{3-3p}L(N)^3.}
\tag{SC4}
\]
For \(p=3/2\), define
\[
K_L(N)=1+\sum_{1\le j\le\lceil2N\rceil}\frac{L(j)^2}{j}.
\]
Then
\[
\boxed{
T_N\le C N^{-3/2}L(N)\,[K_L(N)+L(N)^2].
}
\tag{SC5}
\]
The native capacity input additionally gives
\[
\boxed{B_N\ge cN^{1-p}L(N).}
\tag{SC6}
\]
Consequently \(T_N/B_N\) is integrable in \(dN/N\) on the large real tail. This is a theorem conditional on SC1, not a proof of SC1.

## Radial mass determines a pointwise comparison

The exact Gaussian factorization from the memory proof is
\[
V_N=\pi^{3/2}N^3H_N(1+O(e^{-cN^2})).
\]
Thus SC1 implies that \(H_N\) has index \(\alpha\). The self-contained radial Tauberian calculation in GM44 gives, with \(M(R)=\sum_{|x|\le R}G(x)\),
\[
\frac{M(rN)}{H_N}\longrightarrow
\frac{r^\alpha}{2^\alpha\Gamma(1+\alpha/2)}
\quad(r>0\text{ fixed}).
\tag{SC7}
\]

For integer \(n\) large enough, keep the cube \(\|x\|_\infty\le\lfloor n/3\rfloor\) in \(H_n\). MMS gives \(G(x)\ge q(\|x\|_1)\ge q(n)\) there, and its Gaussian factor is bounded below by a fixed positive constant. The cube contains at least \(cn^3\) sites, so
\[
q(n)\le C H_n/n^3.
\]

For the reverse inequality fix any \(R>\sqrt3\), for example \(R=4\). SC7 shows that
\[
\sum_{\sqrt3n<|x|\le Rn}G(x)\ge c_R H_n
\]
for all sufficiently large integers \(n\). Every point in this annulus satisfies \(\|x\|_\infty>n\), hence \(G(x)\le q(\|x\|_\infty)\le q(n)\) by MMS. Its cardinality is at most \(C_Rn^3\), proving \(q(n)\ge cH_n/n^3\).

For any nonzero lattice point, with \(r=\|x\|_\infty\),
\[
q(3r)\le q(\|x\|_1)\le G(x)\le q(r).
\]
The just-proved axis comparison and fixed-ratio regular variation of \(H\) prove \(G(x)\asymp r^{-p}L(r)\). Norm comparison and the same fixed-ratio bounds replace \(r\) by \(1+|x|\). There are only finitely many points below the onset scale, and each has positive correlation; increasing the constants includes them. This proves SC3 without a pointwise limit or an angular limit.

## Elementary slow-factor and Gaussian bounds

The estimates below need a uniform two-scale bound on \(L\). It follows directly from the monotonicity of \(H_N\) and its ratio limit at two. For every \(\varepsilon>0\), the ratio \(H_{2r}/H_r\) eventually lies between \(2^{\alpha-\varepsilon}\) and \(2^{\alpha+\varepsilon}\). Iterating along dyadic radii and using monotonicity between consecutive dyadic radii gives
\[
\frac{L(r)}{L(N)}
\le C_\varepsilon
\max\{(r/N)^\varepsilon,(r/N)^{-\varepsilon}\}
\qquad(r,N\ge1).
\tag{SC8}
\]
The finite initial interval is absorbed using positivity and continuity of \(H\). This also gives \(L(N)\le C_\varepsilon N^\varepsilon\) and \(L(N)\ge c_\varepsilon N^{-\varepsilon}\).

For \(0<s<3\), the discrete Gaussian convolution satisfies
\[
\sum_y(1+|y|)^{-s}e^{-|x-y|^2/(2N^2)}
\le C_s N^{3-s}(1+|x|/N)^{-s}
\qquad(N\ge1).
\tag{SC9}
\]
Here is a direct proof. For \(|x|\le2N\), split \(|y|\le4N\), whose weighted mass is at most \(CN^{3-s}\), from its dyadic Gaussian tail. For \(|x|=r>2N\), the part with \(|y|\ge r/2\) is at most \(Cr^{-s}\sum_y e^{-|x-y|^2/(2N^2)}\le CN^3r^{-s}\). The other part is at most \(Cr^{3-s}e^{-r^2/(8N^2)}\le CN^3r^{-s}\), since \((r/N)^3e^{-(r/N)^2/8}\) is bounded. These two cases prove SC9.

Choose \(\varepsilon>0\) so that \(0<p-\varepsilon<p+\varepsilon<3\). From SC3 and SC8,
\[
G(y)\le C_\varepsilon N^{-p}L(N)
\left[
\left(\frac{1+|y|}{N}\right)^{-p+\varepsilon}
+
\left(\frac{1+|y|}{N}\right)^{-p-\varepsilon}
\right].
\]
Apply SC9 to the two powers and use \(H_N=N^{3-p}L(N)\). It follows that
\[
(G w_N)(x)\le C_\varepsilon H_N
(1+|x|/N)^{-p+\varepsilon}.
\]
Dividing its square by \(V_N\asymp N^3H_N\) gives the full-space bound
\[
\boxed{
\ell_N(x)^2\le C_\varepsilon N^{-p}L(N)
(1+|x|/N)^{-2p+2\varepsilon}.
}
\tag{SC10}
\]
In particular its inner-region prefactor has no extra \(N^\varepsilon\) loss. The source has never been truncated or renormalized at a second center.

## Squared convolution sum

Suppose first that \(1<p<3/2\). Choose \(\varepsilon>0\) also satisfying
\[
2\varepsilon<3-2p,\qquad
4\varepsilon<4p-3.
\]
For \(|x|\le N\), SC3 and SC8, summed over lattice shells, give
\[
\sum_{|x|\le N}G(x)^2
\le C_\varepsilon L(N)^2N^{2\varepsilon}
\sum_{1\le j\le C N}j^{2-2p-2\varepsilon}
\le C N^{3-2p}L(N)^2.
\tag{SC11}
\]
Finite head terms are included in this bound using SC8. Multiplying by the supremum from SC10 gives an inner contribution at most \(CN^{3-3p}L(N)^3\).

For \(|x|>N\), SC8 gives \(L(1+|x|)^2\le C L(N)^2(|x|/N)^{2\varepsilon}\). Together with SC10 this bounds the outer contribution by
\[
\begin{aligned}
\sum_{|x|>N}G(x)^2\ell_N(x)^2
&\le C_\varepsilon N^{-p}L(N)^3
\sum_{j\ge cN}j^{2-2p}(j/N)^{-2p+4\varepsilon}\\
&\le C N^{3-3p}L(N)^3.
\end{aligned}
\tag{SC12}
\]
The tail converges because \(2-4p+4\varepsilon<-1\). Fixed norm and rounding constants only change \(C\). This proves SC4.

At \(p=3/2\), use the unextracted slow factor for the inner shells:
\[
\sum_{|x|\le N}G(x)^2\le C K_L(N).
\]
The same outer calculation remains valid after choosing \(4\varepsilon<3\), and gives \(CN^{-3/2}L(N)^3\). SC10 then proves SC5. No replacement of \(K_L(N)\) by \(L(N)^2\log N\) is made; that replacement need not follow from slow variation alone.

For comparison, if the separate two-sided pure-power envelope \(G(x)\asymp(1+|x|)^{-p}\) is assumed in the actual state, the direct convolution estimate gives
\[
V_N\asymp N^{6-p},\qquad
\ell_N(x)^2\le C N^{-p}(1+|x|/N)^{-2p}.
\]
The same shell sums consequently prove exactly
\[
T_N\le
\begin{cases}
C N^{3-3p},&1<p<3/2,\\
C N^{-3/2}\log(2+N),&p=3/2.
\end{cases}
\tag{SC13}
\]
This pure-power comparison does not itself assert Gaussian regular variation. Conversely a fixed Gaussian variance amplitude under SC1 gives a bounded slow factor and permits these upper rates through the preceding bounds.

## Native Binder denominator

The retained complete proof in work/native-path-capacity-anchor.md, equation (4.7), gives for this fixed positive Gaussian probe
\[
B_N\ge\frac{c}{N^3}
\sum_{\|x\|_\infty\le\rho N}
G(x)\frac{1+\|x\|_\infty}
{1+2\sum_{j=1}^{\|x\|_\infty}\Gamma(j)},
\quad
\Gamma(j)=\sup_{\|y\|_\infty\ge j}G(y).
\tag{SC14}
\]
The factor two between \(B_N\) and the capacity manuscript's \(\delta_N\) is absorbed in \(c\). Its native component, independent augmented component, source-pair law, and actual variance normalization are unchanged.

MMS gives \(\Gamma(j)=q(j)\). By SC3 and SC8, choose \(0<\eta<p-1\) to obtain \(q(j)\le C_\eta j^{-p+\eta}\). Therefore the denominator in SC14 is bounded by one finite constant, independent of \(N\). On the shell \(\rho N/2<\|x\|_\infty\le\rho N\), SC3 and SC8 give \(G(x)\ge cN^{-p}L(N)\). The shell contains at least \(cN^3\) points, and its path numerator is at least \(cN\). Keeping this shell in SC14 proves SC6.

The strict inequality \(p>1\) is used here to sum the path energy. The endpoint \(p=1\), corresponding to \(\alpha=2\), is not included. No constant lower limit of \(B_N\) is inferred.

## Relative integrability and boundary of use

For \(1<p<3/2\), SC4 and SC6 give
\[
\boxed{
\frac{T_N}{B_N}\le C N^{2-2p}L(N)^2.
}
\tag{SC15}
\]
Choose any \(0<\eta<p-1\) in SC8. The right side is at most \(C_\eta N^{-2(p-1)+2\eta}\), which is integrable in \(dN/N\).

For \(p=3/2\), SC5 and SC6 give
\[
\boxed{
\frac{T_N}{B_N}\le C N^{-1}[K_L(N)+L(N)^2].
}
\tag{SC16}
\]
For every \(\eta>0\), SC8 implies \(K_L(N)+L(N)^2\le C_\eta N^{2\eta}\). Choosing \(\eta<1/2\) proves logarithmic-scale integrability at the endpoint as well. In the pure-power case SC13 gives the explicit relative bounds \(CN^{2-2p}\) and \(CN^{-1}\log(2+N)\), respectively.

Thus
\[
\boxed{\int_{N_0}^{\infty}\frac{T_N}{B_N}\,\frac{dN}{N}<\infty}
\tag{SC17}
\]
under SC1. This file proves the two-point and denominator estimates only. A separate component-deletion estimate relating a vacuum-response measure to \(z^4T_N\) is not an input or a conclusion here. If independently established, such an estimate can be combined with SC17 and the already retained \(\mathscr D_N(z)\asymp_Z z^4B_N\) comparison on bounded positive \(z\) intervals.

The resulting possible application would still concern the particular local vacuum response. It would not identify that response with the original signed surplus-radius quantity or prove a fixed pure-power variance amplitude.

## Retained source and read scope

The memory input is batch12-amplitude-gaussian-radius-memory.md, frozen SHA256 7a8f4501ce388170d3d6ccc8c21b43463e2ceac11dbba473b594151e4e8d88fd, especially its exact Gaussian factorization and radial mass formula GM44. That full proof was authored here and independently reviewed in this batch.

The complete native capacity proof was reread during the immediately preceding VC refinement: work/native-path-capacity-anchor.md has SHA256 98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3. Only its stated actual-model source-distance bound is used in SC14. The scalar surplus comparison, if later used, is ES24 in work/even-taylor-surplus-radial-flow.md, SHA256 cefcb17213ebd8083e97e9e5b95faa2f900c25fbb083cbbd4021d4314481c1b9.

No later repository checkpoint, numerical test, or exact-current checker was consulted for SC1–SC17. The conditional hypothesis and every slow-factor loss remain explicit.
