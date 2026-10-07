# Batch 26: branch-count consequences and two checked supplements

Scratch-only derivation by the early-unit source auditor. No repository file or forum entry is changed. This supplements the root manuscript `work/source-component-branch-count.md`, whose BN1–BN25 were read completely and reconstructed; the root may still be editing its publication bytes. The precise main-manuscript hash will therefore be bound by its final independent review, not inferred from an intermediate read.

The consequences below concern the original ordered source-pair, sourced-plus-vacuum component. They count vertices of degree at least three in the graph induced by its complete vertex set. They do not count branches of occupied current edges, native first-current branches, or physical intersections between two components.

## 1. Inputs and normalization

For a finite simple graph H of maximum degree six, common edge coupling with \(0<\tanh\beta\le13/50\), and nonzero nonnegative source w, write

\[
F=G_Hw,\quad V=wG_Hw,\quad W=\sum_xw_x,\quad
m=\max_xw_x,\quad \mathsf S=\frac{V}{mW},\quad
e_w=\frac{\sum_xw_x^2}{V}.
\tag{S1}
\]

Thus \(e_w\mathsf S\le1\). This manuscript's \(\mathsf S\) is source-scale invariant; the unscaled source-mass scale of WC is \(V/W=m\mathsf S\). There is no additional division by m in formulas below involving \(\mathsf S\).

Let Q choose ordered endpoints x,y with mass (w_xw_yG_H(x,y)/V), then independent currents with boundaries \(x\triangle y,\varnothing\), and retain the complete component K of x. Diagonal pairs and all vacuum attachments remain. Define

\[
b=b_H(K)=\#\{z\in K:\deg_{H[K]}z\ge3\},\quad
M=M_w(K)=\sum_{z\in K}w_z,\quad
\mathcal A=\{b\le\varepsilon |K|\}.
\]

The finite AI2 theorem gives universal \(\varepsilon,c_0,C_0>0\), which can be chosen with \(\varepsilon<1\), such that

\[
E_Q[e^{c_0|K|};\mathcal A]\le C_0e_w.
\tag{S2}
\]

The source-proportional WC9 theorem gives, for \(Z=M/(m\mathsf S)>0\),

\[
E_Qe^{-tZ}\le(1+t)^{-1},\qquad
Q(Z\le u)\le u e^{1-u}\ (0<u\le1),\qquad
E_QZ^{-r}\le\Gamma(1-r)\ (0<r<1).
\tag{S3}
\]

Every normalizer in S1–S3 is that of the same finite graph and source. These inputs apply to exactly the same Q; there is no root reweighting or conditioning on survival between them.

For explicit constants convenient below put

\[
C_1=C_0\sup_{n\ge1}ne^{-c_0n},\qquad
C_{\log}=C_0\sup_{n\ge1}e^{-c_0n}\log_+(\varepsilon n).
\tag{S4}
\]

Both are finite. In particular \(E[|K|;\mathcal A]\le C_1e_w\) and \(E[\log_+(\varepsilon|K|);\mathcal A]\le C_{\log}e_w\).

## 2. Check of the Laplace, singleton and moment consequences

On \(\mathcal A^c\), \(b>\varepsilon|K|\ge\varepsilon M/m\). Therefore

\[
Q\{b\le\varepsilon u\mathsf S\}\le u e^{1-u}+C_0e_w,
\tag{S5}
\]

and, for all \(t\ge0\),

\[
\begin{split}
E e^{-tb/(\varepsilon\mathsf S)}
&\le\frac1{1+t}
 +\min\{C_0e_w,C_1e_wt/\mathsf S\}\\
&\le\frac1{1+t}+C e_w\min\{1,t/\mathsf S\}.
\end{split}
\tag{S6}
\]

Indeed the difference from \(e^{-tZ}\) is nonpositive off \(\mathcal A\), while its positive part on \(\mathcal A\) is at most \(1-e^{-tZ}\le\min(1,t|K|/\mathsf S)\). This refined error vanishes at t=0. No derivative of a constant additive error is used.

By the exact occupancy identity \(Q(z\in K)=F_z^2/V\),

\[
EM=\frac1V\sum_z w_zF_z^2\ge\frac{V}{W}=m\mathsf S.
\]

Subtracting the bad-class mass, which is bounded by \(mC_1e_w\), gives

\[
Eb\ge\varepsilon(\mathsf S-C_1e_w).
\tag{S7}
\]

This is an extended-expectation statement when used in the infinite original state.

For a singleton one must have equal source endpoints. Summing the two currents on the complement gives the exact identity

\[
Q(|K|=1)=\frac1V\sum_xw_x^2
 \left(\frac{Z_{H\setminus\{x\}}}{Z_H}\right)^2,
\tag{S8}
\]

where Z is the normalized spin partition function, equivalently the sourceless current partition function. Integrating out the isolated spin yields

\[
\frac{Z_H}{Z_{H\setminus\{x\}}}
=E_{H\setminus\{x\}}\cosh\Bigl(\beta\sum_{y\sim x}\sigma_y\Bigr)
\le\cosh(\beta d_H(x))\le e^{6\beta}.
\]

Consequently

\[
e^{-12\operatorname{arctanh}(13/50)}e_w
\le Q(|K|=1)\le Q(b=0)\le C_0e_w.
\tag{S9}
\]

The sharper lower constant \(\cosh(6\beta)^{-2}\) is also valid. The main manuscript's simpler constant is correct. In every nonzero-source experiment \(e_w>0\), so \(E b^{-r}=\infty\) for every r>0. The regularizing +1 cannot be removed.

For r>0 put \(A=\varepsilon\mathsf S\). Gamma integration and S6 give

\[
E\left(\frac{A}{1+b}\right)^r
\le J_r(A)+C_0e_wA^r,
\quad
J_r(A)=\frac1{\Gamma(r)}\int_0^\infty
\frac{t^{r-1}e^{-t/A}}{1+t}\,dt.
\tag{S10}
\]

For (0<r<1), \(J_r(A)\le\Gamma(1-r)\). Together with \(e_w\mathsf S\le1\), this gives a uniform bound for \(E(\mathsf S/(1+b))^r\); when \(\mathsf S<1\), use \(\mathsf S/(1+b)\le\mathsf S<1\) directly. For (r>1), \(J_r(A)\le A^{r-1}/(r-1)\). For r=1, splitting the integral at 1 and \(A\vee1\) gives \(J_1(A)\le C+\log(1+A)\). These are the main manuscript's three ranges and require no moment generating function for b.

For the full original Gaussian source (w_N(x)=e^{-|x|^2/(2N^2)}), m=1 and

\[
e_N\mathsf S_N
=\frac{\sum_x e^{-|x|^2/N^2}}{\sum_x e^{-|x|^2/(2N^2)}}
\longrightarrow2^{-3/2}.
\tag{S11}
\]

Thus the zero-branch atom has order \(\mathsf S_N^{-1}\). For r>1 it alone gives the matching lower bound of order \(\mathsf S_N^{r-1}\) for \(E(\mathsf S_N/(1+b))^r\). At r=1 it gives only a positive constant lower bound, while S10 gives \(C\log(2+\mathsf S_N)\) above. No endpoint logarithmic divergence has been established.

## 3. Sharper logarithmic lower bound

There is a direct improvement of the fixed fractional-moment consequence BN16. On any finite graph, log Z is integrable: a positive-source endpoint belongs to K, there are finitely many positive source values, and M is bounded above by W. Jensen's inequality applied to (Z^{-r}) and S3 gives

\[
-rE\log Z\le\log E Z^{-r}\le\log\Gamma(1-r).
\]

Sending r down to zero and using the derivative of log Gamma at one yields

\[
E\log Z\ge-\gamma_{\rm E},
\tag{S12}
\]

where \(\gamma_{\rm E}\) is Euler's constant.

The same argument applies directly to the canonical full Gaussian law once WC19 is established. At each fixed N, \(0<M\le W_N<\infty\). The positive part of log Z is bounded. For one fixed (0<r<1), the inequality \(\log_+(1/Z)\le Z^{-r}/r\) and WC19 control the negative part. Thus log Z is integrable even though a Gaussian-source endpoint may lie arbitrarily far from the origin and M has no deterministic positive lower bound. Neither differentiation under an unbounded expectation nor a limit of finite-volume logarithms is needed.

Pointwise, in either the finite graph or this canonical law,

\[
\log(1+b)
\ge\log(\varepsilon M/m)
-1_{\mathcal A}\log_+(\varepsilon M/m)
\ge\log(\varepsilon M/m)
-1_{\mathcal A}\log_+(\varepsilon|K|).
\]

On the good event the first inequality follows from \(b>\varepsilon M/m\); on the bad event its right-hand side is nonpositive. Combining S4 and S12 gives the sharper estimate

\[
\boxed{\quad
E\log(1+b)\ge\log(\varepsilon\mathsf S)
-\gamma_{\rm E}-C_{\log}e_w.
\quad}
\tag{S13}
\]

The nonnegative left-hand expectation may be +infinity. The right-hand quantity is a finite well-defined number. The penalty is (O(e_w)), with no \(e_w\log\mathsf S\) factor. For the original Gaussian widths, \(e_N\to0\), so

\[
\limsup_{N\to\infty}
\left[\log\mathsf S_N-E\log(1+b(K))\right]
\le\gamma_{\rm E}-\log\varepsilon,
\tag{S14}
\]

allowing the bracket to be negative infinity. This does not establish integrability of the positive logarithm, a matching upper bound, or tightness of \(b/\mathsf S_N\) at infinity.

## 4. Unconditional bubble input and the actual infinite first moment

The relevant primary theorem is Duminil-Copin–Panis, *New lower bounds for the (near) critical Ising and phi-four models' two-point functions*, arXiv:2404.05700v2, [Theorem 1.8](https://arxiv.org/html/2404.05700v2). Its model is the nearest-neighbor zero-field Ising model with the free-exhaustion infinite state from (1.1)–(1.3). It states critical bubble divergence in dimensions three and four. There is no white-tangent, covariance power-law, Gaussianizing, or fourth-defect assumption.

In this check the model definition, Theorem 1.3 and the complete proof of Theorem 1.8, (1.35)–(1.41), were directly read in the primary v2 HTML. In dimension three, Cauchy–Schwarz and MMS bound the denominator of (1.13) by \(C n^{3/2}\sqrt{B_{4n}}\). Thus \(G_c(ne_1)\ge c/(n^{3/2}\sqrt{B_{4n}})\). If the bubble were bounded, the weighted axial square sum would dominate a harmonic series, contradicting the MMS bound (1.37). The underlying random-current proof of Theorem 1.2 was not newly reread. This is a theorem adoption with its short deduction checked, not a claimed fresh audit of the entire primary paper.

In the canonical complete-component law established using the fixed-N source cutoff, outer-box screen and endpoint-mixture passage, the exact occupancy formula gives by Tonelli

\[
E_{Q_N}|K|=\frac1{V_N}\sum_zF_N(z)^2.
\tag{S15}
\]

For every fixed (N>0), (w_N(0)=1) and ferromagnetic correlations are nonnegative, so \(F_N(z)\ge G_c(z)\). The primary theorem therefore gives

\[
E_{Q_N}|K|=\infty.
\tag{S16}
\]

The passed AI estimate still gives \(E[|K|;\mathcal A]\le C_1e_N<\infty\). Hence \(E[|K|;\mathcal A^c]=\infty\), and the pathwise \(b>\varepsilon|K|\) there yields

\[
\boxed{\qquad E_{Q_N}b(K)=\infty
\quad\text{for every fixed Gaussian width }N>0.\qquad}
\tag{S17}
\]

The complete component is almost surely finite by the independent reflected screen; this does not conflict with its infinite first moment. S17 makes explicit why S7 must not be described as a finite mean comparison or finite first-moment calibration. It also does not by itself disprove upper-tail tightness along N: tight distributions can have infinite means.

## 5. Exact source pins and limit scope

The peer input is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/accepted-interaction-response.md` at remote main `1ceed41df13de010e0050c2f52e16c7a84474de0`: 21,556 bytes, Git blob `a47a6371f109c67a4e20d37ed7e4e600166f5905`, SHA-256 `284f5abd20c4bb65c0e72d0d5fbd64f5869bfdc54059aa4cfdcc4f7a05ca6f38`. The complete AI1–AI39 was previously read and reconstructed in `post25-335/intake.md`; AI2–AI3 and its actual-degree recursion were reopened in this check. Its critical-temperature certificate remains an attributed input, not a newly repeated primary-source audit.

The own WC proof is `work/weighted-clock-source-mass.md`: 19,452 bytes, Git blob `00033e30d872de8bd93b3873be65ddfb92379d20`, SHA-256 `1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0`. Its full proof was authored and independently audited in batch 21; WC9, WC19 and the entire relevant component-passage section were checked again here.

The retained secondary bubble adoption is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/augmented-iic-infinite-overlap.md`, fetched at fixed `18cfbfb38e5737cf6ed73278376a59634ab1a7a2`: 21,146 bytes, Git blob `220a6e7cd39fa3f1ea5c415f09727e11613ce8e4`, SHA-256 `5620eb6efadad2a237b6f2931e618a04383bd100f308829fb0920697ef1c2168`. Only §1's original covariance definition and explicit Theorem 1.8 adoption were reopened for this supplement. Its IIC overlap proof is not needed for S15–S17 and is not adopted as a replacement for Q_N.

The complete-component passage is the one reconstructed in `post25-335/intake.md` §5 and the root's BN20–BN21: fix N, then finite Gaussian source cutoff; take the true free outer-box limit using the unconditional reflected screen to obtain tightness on complete finite vertex sets and hence total variation; finally remove the source cutoff by endpoint-law total variation. The exponential low-class observable passes through bounded truncations and monotone convergence. Source mass uses its deterministic Gaussian tail bound and WC's canonical law. Only after these steps may N vary. Local current convergence alone is insufficient, and no infinite adaptive deletion history or finite-volume normalization substitution is used.

S13 and S17 are additional deductions from these actual inputs. None supplies a positive original fourth amplitude, a native-current capacity bound, a plane-contact lower bound, or the positive accepted interaction bracket required for the original scaling-limit goal.
