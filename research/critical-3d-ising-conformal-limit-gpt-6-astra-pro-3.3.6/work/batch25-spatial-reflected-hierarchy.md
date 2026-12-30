# A fixed spatial hierarchy with susceptibility valleys and a positive native reflected functional

Unit Ising 3.3.6. Date 2026-10-12 UTC. Joint development: `/root` proposed the massive lattice Green hierarchy and the strip mechanism; `/root/conformal_os_bridge` derived the lattice estimates and wrote this manuscript. The scalar hierarchy and its scale bookkeeping are credited to the already published [HS]. This is an author manuscript for a separate nonparticipant review. The original nearest-neighbor Ising scaling-limit goal remains open.

## 1. Statement, exact geometry, and scope

Use the nearest-neighbor Laplacian on \(\mathbb Z^3\), with Fourier symbol

\[
 \lambda(k)=2\sum_{\ell=1}^3(1-\cos k_\ell),\qquad
 K_m(x)=\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
       \frac{e^{ik\cdot x}}{\lambda(k)+m^2}\,dk
       =(-\Delta+m^2)^{-1}(0,x),\quad m>0.
 \tag{RH1}
\]

Fix all weights and masses once and for all:

\[
 w_j=2^{-3^j},\quad L_j=w_j^{-4},\quad m_j=L_j^{-1},\quad
 W=\sum_{j\ge0}w_j,\qquad
 Z=\sum_{j\ge0}w_jK_{m_j}(0),\qquad
 G(x)=\frac1Z\sum_{j\ge0}w_jK_{m_j}(x).
 \tag{RH2}
\]

Here \(w_{j+1}=w_j^3\), \(L_0=16\), and \(1/2\le W\le2/3\). Every \(L_j\) and \(N_j=w_j^{-5}\) is an integer. We prove below that \(0<Z<\infty\). All constants are fixed positive finite numbers for this single covariance; none depends on a subsequently selected scale or hierarchy index.

For any covariance \(H\) considered below, put

\[
 \Lambda_R=[-R,R]^3\cap\mathbb Z^3,\quad
 \chi_H(R)=\sum_{x\in\Lambda_R}H(x),\quad
 B_H(R)=\sum_{x\in\Lambda_R}H(x)^2.
\]

For an integer \(R\ge1\), use the site reflection
\(\mathcal R_Rx=(2R-x_1,x_2,x_3)\) and the functional

\[
 \mathcal F_R(H)=
 \sum_{\substack{x,y\in\Lambda_R\\y\sim x}}
 [H(x)-H(\mathcal R_Rx)]\,H(y-\mathcal R_Ry).
 \tag{RH3}
\]

The sum is ordered: both orientations of a permitted edge are included, and both endpoints must belong to the closed cube. The second factor equals \(q_H(2(R-y_1))\), where \(q_H(n)=H(ne_1)\). For \(H=G\) and the sign covariance \(S\) constructed below, the onsite value \(q_H(0)=1\) is retained. A first endpoint on the reflection plane has zero first difference.

**Spatial hierarchy theorem.** The covariance \(G\) is normalized, positive entrywise, strictly positive definite on every finite set, translation invariant and cubic symmetric. It has coordinate site and bond reflection positivity, the real MMS comparisons, and the Fourier comparisons and infrared bound specified in Section 4. It is the covariance of a centered Gaussian field whose law is reflection positive. Moreover,

\[
 \boxed{\inf_{R\in\mathbb N,\ R\ge1}\mathcal F_R(G)>0,\qquad
 \limsup_{R\to\infty}\frac{\chi_G(R)}{R^{3/2}}=\infty,
 \qquad
 \liminf_{R\to\infty}\frac{\chi_G(R)}{R^{3/2}}=0.}
 \tag{RH4}
\]

The susceptibility limits allow all real radii. In addition, \(\chi_G(R)/R^{4/3}\to\infty\), the sliding upper comparison with exponent two holds, and \(B_G(R)/\log(2+R)\to\infty\). Taking the coordinatewise sign of the Gaussian field gives a bounded, associated, globally spin-flip symmetric field with full finite-pattern support and coordinate reflection positivity at the law level. Its covariance has the same conclusions in (RH4), the same susceptibility and bubble comparisons, real MMS, and a Fourier infrared bound. Exact Fourier monotonicities are asserted for \(G\) only.

The geometry in (RH3) is exactly the one in [DCP, Theorem 1.2, (1.12)][DCP] and [RF, RF2][RF]. DCP prove their inequality for the specified Ising and related models, with a temperature factor and an eligible range bounded by their sharp length. At the critical endpoint that length is infinite. Here we prove a constant lower bound on the same numerical functional for an auxiliary fixed covariance, without assigning it an Ising critical temperature or applying their theorem to it. Any one fixed positive prefactor \(\beta_*\) multiplying (RH3) is absorbed into its lower-bound constant; this introduces no variable-temperature or near-critical quantifier. Thus (RH4) tests the force of the complete geometric inequality together with the properties explicitly proved here. It supplies no nearest-neighbor Ising counterexample.

## 2. Uniform lattice estimates

Let \(p_t(n)\) be the distribution of the difference of two independent Poisson variables with mean \(t\). Its Fourier transform is \(e^{-2t(1-\cos u)}\). The resolvent has the positive representation

\[
 K_m(x)=\int_0^\infty e^{-m^2t}
              p_t(x_1)p_t(x_2)p_t(x_3)\,dt.
\]

We will use, for every fixed \(0\le A<\infty\),

\[
 0<p_t(n)\le p_t(0)\le C(1+t)^{-1/2},\qquad
 p_t(n)\ge c_A t^{-1/2}
 \quad(t\ge1,\ |n|\le A\sqrt t).
 \tag{RH5}
\]

The upper bound follows by taking the absolute value in the Fourier formula and using \(1-\cos u\ge2u^2/\pi^2\) on \([-\pi,\pi]\). The lower bound has the following elementary proof, included to make its mass and scale uniformity explicit. Write \(a_t(k)=e^{-t}t^k/k!\), \(k\ge0\). Since \(a_t(k+1)/a_t(k)=t/(k+1)\), \(u=\lfloor t\rfloor\) is a mode. Chebyshev's inequality puts probability at least \(3/4\) in \(|k-t|\le2\sqrt t\), an interval containing at most \(6\sqrt t\) integers when \(t\ge1\). Hence \(a_t(u)\ge1/(8\sqrt t)\).

Fix \(B\ge1\) and \(t\ge4B^2\). If \(|k-t|\le B\sqrt t\), compare \(a_t(k)\) with this mode through adjacent ratios. For \(k\ge u\) the ratio is at least
\((1+B/\sqrt t)^{-(B\sqrt t+1)}\), and for \(k<u\) it is at least
\((1-B/\sqrt t)^{B\sqrt t+1}\). The inequalities
\(\log(1+v)\le v\) and \(\log(1-v)\ge-2v\) for \(0\le v\le1/2\) give in both cases
\(a_t(k)\ge c_B/\sqrt t\).

Take \(B=A+1\) and \(t\ge\max(16,4B^2)\). For \(0\le n\le A\sqrt t\), retain the integers
\(\ell\in[t-\sqrt t/4,t+\sqrt t/4]\) in
\(p_t(n)=\sum_{\ell\ge0}a_t(\ell)a_t(\ell+n)\).
There are at least \(\sqrt t/4\) such integers; both arguments lie within \(B\sqrt t\) of \(t\). Their products give the lower bound in (RH5). Symmetry covers negative \(n\). For the remaining compact interval \(1\le t\le T_A\), only integers \(|n|\le M_A:=\lceil A\sqrt{T_A}\rceil\) occur. The term \(\ell=0\) gives
\(p_t(n)\ge e^{-2T_A}/M_A!\), which also bounds it below by a constant times \(t^{-1/2}\). No asymptotic theorem, numerical enumeration, or scan is used.

The exact identity needed for the reflected difference is

\[
 p_t(n-1)-p_t(n+1)=\frac n t p_t(n),
 \qquad n\in\mathbb N,\ n\ge1,\ t>0.
 \tag{RH6}
\]

To verify it, integrate the derivative of
\(e^{-2t(1-\cos u)}\sin(nu)\) over \([-\pi,\pi]\); the endpoint term vanishes. The product-to-sum formula for \(\sin u\sin(nu)\) gives (RH6) with the displayed factor \(n/t\).

One immediate consequence of (RH5), by retaining \(t\in[r^2,2r^2]\), is

\[
 K_m(x)\ge\frac c r
 \quad\text{if }r\in\mathbb N,\ r\ge1,\ mr\le1,
                    \|x\|_\infty\le r.
 \tag{RH7}
\]

Here the three heat-kernel factors are at least \(c/r\), the mass factor is at least \(e^{-2}\), and the time interval has length \(r^2\).

The more specific uniform reflected estimate is

\[
 \boxed{K_m(R-k,z_2,z_3)-K_m(R+k,z_2,z_3)
               \ge c\,\frac{k}{R^2}}
 \tag{RH8}
\]

whenever \(R\ge16\) and \(1\le k\le R/2\) are integers,
\(|z_2|,|z_3|\le R/4\), and \(mR\le1\). Indeed, (RH6) telescopes exactly as

\[
 p_t(R-k)-p_t(R+k)
 =\sum_{a=0}^{k-1}\frac{R-k+1+2a}{t}
                       p_t(R-k+1+2a).
\]

Every summand is nonnegative for all \(t>0\). On \(R^2\le t\le2R^2\), its index lies between \(R/2\) and \(3R/2\), so (RH5) bounds each summand below by \(c/R^2\). The two transverse factors are at least \(c/R\). Integrating the retained positive portion, with mass factor at least \(e^{-2}\), proves (RH8). This is a lower bound on the exact lattice reflection difference, obtained before the time integral. In particular it does not subtract two approximate Green-function asymptotics or assume that an off-axis scalar spectral measure is positive.

## 3. Normalization, positive definiteness, and MMS

The diagonal is uniformly bounded above for all masses:
\(K_m(0)\le C\int_0^\infty(1+t)^{-3/2}\,dt<\infty\).
For \(0<m\le1\), retaining \(0\le t\le1\) and the no-jump event in each Poisson coordinate gives \(K_m(0)\ge e^{-7}\). Thus
\(e^{-7}W\le Z\le CW\), proving the fixed positive normalization. Positive entries follow from the time representation.

The spectral density of \(G\) is

\[
 h_G(k)=\frac1Z\sum_{j\ge0}\frac{w_j}{\lambda(k)+m_j^2},
 \qquad 0<h_G(k)\le\frac{W}{Z\lambda(k)}\quad(k\ne0).
 \tag{RH9}
\]

Since \(\lambda(k)\asymp|k|^2\) near zero, the upper bound is integrable in three dimensions. The value at zero may be infinite. Fubini is justified by the sum of the finite diagonal integrals. For distinct sites \(x_i\) and a nonzero coefficient vector \(a\),
\(\int h_G(k)|\sum_i a_i e^{ik\cdot x_i}|^2\,dk>0\), since a nonzero trigonometric polynomial is not zero almost everywhere. This proves strict finite-set positive definiteness, and hence \(G(0)=1>G(x)\) for \(x\ne0\). Translation and cubic symmetries follow from the symbol.

We reuse the heat-kernel MMS argument already written in [SC, Section 3][SC]. Its needed elementary content is as follows. The Poisson sequence and its reflection are log-concave with no internal zeros. Convolution preserves this property: monotone adjacent ratios are equivalent to nonnegative order-two minors of the associated Toeplitz matrix, and the Cauchy–Binet formula preserves those minors under convolution. Finite intermediate sums followed by their increasing limit justify this for summable sequences. Consequently \(p_t\) is symmetric, positive, and log-concave. It decreases on nonnegative integers, and its adjacent ratios give
\(p_t(a)p_t(b)\ge p_t(a+b)p_t(0)\) for \(a,b\ge0\).
Applying this twice yields

\[
 p_t(\|x\|_1)p_t(0)^2
 \le\prod_{\ell=1}^3p_t(x_\ell)
 \le p_t(\|x\|_\infty)p_t(0)^2.
\]

Every positive time and mass mixture inherits these inequalities and coordinate monotonicity. Writing \(q(n)=G(ne_1)\), we have

\[
 q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),\qquad
 q(n+1)\le q(n),\qquad
 G(x)-G(\mathcal R_Rx)\ge0\quad(x_1\le R).
 \tag{RH10}
\]

The last assertion uses \(|2R-x_1|\ge|x_1|\). It holds mass by mass as well as for \(G\). Thus every term omitted from a lower estimate of the complete functional (RH3) is nonnegative.

## 4. Exact coordinate reflection positivity and the retained Fourier comparisons

The resolvent calculation in [SC, Section 2][SC] applies directly. For transverse momentum \(q=(k_2,k_3)\), set

\[
 D=m^2+2(1-\cos q_2)+2(1-\cos q_3)>0,\quad
 r_D=\frac{D+2-\sqrt{D(D+4)}}2\in(0,1).
\]

The identity \(r_D+r_D^{-1}=D+2\), or a geometric Fourier series, gives

\[
 \frac1{2\pi}\int_{-\pi}^{\pi}
       \frac{e^{ikn}}{D+2-2\cos k}\,dk
 =\frac{r_D^{|n|}}{\sqrt{D(D+4)}}.
 \tag{RH11}
\]

For finitely supported \(f\) on \(H_+=\{x_1\ge0\}\), the covariance form for the site reflection \(\theta_sx=(-x_1,x_2,x_3)\) is therefore

\[
 \sum_{x,y\in H_+}\overline{f(x)}K_m(\theta_sx-y)f(y)
 =\int_{[-\pi,\pi]^2}
 \frac{\left|\sum_{x\in H_+}f(x)r_D^{x_1}e^{iq\cdot x_\perp}\right|^2}
      {\sqrt{D(D+4)}}\,\frac{dq}{(2\pi)^2}\ge0.
 \tag{RH12}
\]

For the bond reflection \(\theta_bx=(-1-x_1,x_2,x_3)\), the integrand has the extra positive factor \(r_D\). Sum with weights \(w_j/Z\) to obtain both forms for \(G\). Absolute convergence of every finite form follows from \(|K_m(x)|\le K_m(0)\) and the diagonal sum defining \(Z\). Translations and coordinate symmetries cover all coordinate site and bond planes. This proves a covariance property; Section 7 constructs and checks the Gaussian law separately.

Each summand of (RH9) decreases in \(\lambda\). Thus the density decreases in each \(|k_\ell|\in[0,\pi]\), and

\[
 h_G(k)\le h_G(\|k\|_\infty e_1),\qquad
 h_G(k)\ge h_G(\|k\|_1e_1)\quad(\|k\|_1\le\pi).
 \tag{RH13}
\]

For the second assertion, combine coordinates using
\((1-\cos(a+b))-(1-\cos a)-(1-\cos b)
=4\sin(a/2)\sin(b/2)\cos((a+b)/2)\ge0\)
when \(a,b\ge0\) and \(a+b\le\pi\). Along the axis,
\(t^2/(m^2+2(1-\cos t))\) increases for \(0<t\le\pi\): after a positive factor is removed, its derivative has the sign of
\(m^2+2(1-\cos t)-t\sin t\ge0\).
The last inequality follows from \(\sin u-u\cos u\ge0\) for \(0\le u\le\pi/2\), with \(u=t/2\). Positive summation proves the same monotonicity of \(t^2h_G(te_1)\). Equation (RH9) is the Fourier infrared upper bound. These are the precise Fourier comparisons asserted here; no additional spectral monotonicity is implicit.

## 5. The complete reflected functional at every integer scale

Fix \(R\ge16\), and choose the unique \(j\ge0\) with \(L_j\le R<L_{j+1}\). Retain only the following actual ordered internal edges in (RH3):

\[
 \frac{L_j}{4}\le k\le\frac{L_j}{2},\qquad
 x_1=R-k,\qquad |x_2|,|x_3|\le\lfloor R/4\rfloor,
 \qquad y=x+e_2.
 \tag{RH14}
\]

All endpoints are lattice sites in the cube, including at \(j=0\). Indeed \(L_j\) is divisible by four, \(k\le R/2\), and \(\lfloor R/4\rfloor+1\le R\). There are at least \(cR^2\) transverse choices for each \(k\), and \(y_1=x_1\).

For the first difference, retain component \(j+1\). Since \(m_{j+1}R<1\), (RH8) gives its contribution at least
\(cZ^{-1}w_{j+1}k/R^2\). Retain component \(j\) in the second factor. Its argument is \(2ke_1\) with \(2k\le L_j\), so (RH7) gives at least \(cZ^{-1}w_j/L_j\). All discarded mass contributions to the first difference and all discarded ordered edges are nonnegative by (RH10). Hence

\[
 \begin{split}
 \mathcal F_R(G)
 &\ge\frac{c}{Z^2}\,w_{j+1}w_j
   \sum_{k=L_j/4}^{L_j/2}R^2\frac{k}{R^2}\frac1{L_j}\\
 &\ge\frac{c'}{Z^2}\,w_{j+1}w_jL_j
   =\frac{c'}{Z^2}>0.
 \end{split}
 \tag{RH15}
\]

The lower estimate on the sum uses at least \(L_j/4\) terms, each with \(k\ge L_j/4\). The identity \(w_{j+1}w_jL_j=1\) is exact. Thus the constant survives every gap between adjacent mass scales.

For each integer \(1\le R<16\), the edge \(x=0,y=e_2\) contributes
\([1-G(2Re_1)]G(2Re_1)>0\). Strict positive definiteness and entrywise positivity proved in Section 3 justify both inequalities. There are only finitely many such scales, so one smaller positive constant completes the assertion in (RH4). This finite-scale extension is qualitative; it uses no numerical enumeration.

## 6. Susceptibility, peaks, valleys, and the other coarse bounds

For integers \(R,L\ge1\), the occupation-time representation gives

\[
 \chi_{K_{1/L}}(R)
 =\int_0^\infty e^{-t/L^2}
    \mathbb P(X_t\in\Lambda_R)\,dt
 \asymp\min(R^2,L^2),
 \tag{RH16}
\]

with constants uniform in both parameters. Here \(X_t\) has independent coordinate kernels \(p_t\). For the upper bound, the total time integral is \(L^2\). Also (RH5) bounds the probability by
\(\min(1,CR^3(1+t)^{-3/2})\); integrate first up to \(R^2\) and then its tail to obtain \(CR^2\). For the lower bound, let \(r=\min(R,L)\) and retain \(r^2\le t\le2r^2\), restricting positions to \(\Lambda_r\). Each of its order \(r^3\) sites has probability at least \(c/r^3\), by (RH5), while the mass factor is at least \(e^{-2}\). This proves (RH16), including \(r=1\).

Tonelli's theorem now gives the actual spatial comparison

\[
 \chi_G(R)\asymp Z^{-1}M(R),\qquad
 M(R):=\sum_{i\ge0}w_i\min(R^2,L_i^2),\quad R\ge1.
 \tag{RH17}
\]

It holds for real radii as well: \(\Lambda_R=\Lambda_{\lfloor R\rfloor}\), and replacing \(R\) by its floor changes \(M(R)\) by at most a factor four for \(R\ge1\).

The following bookkeeping is the same hierarchy calculation as [HS, HS13–HS17][HS], now attached by (RH16) to a spatial susceptibility. Geometric domination gives
\(\sum_{i\le j}w_iL_i^2\le2w_j^{-7}\) and
\(\sum_{i\ge j+1}w_i\le(4/3)w_j^3\), with the last retained term also giving the corresponding lower bounds. In fact, for \(L_j\le R<L_{j+1}\),

\[
 M(R)=\sum_{i\le j}w_iL_i^2+R^2\sum_{i\ge j+1}w_i,
 \qquad
 \chi_G(R)\asymp w_j^{-7}+w_j^3R^2.
 \tag{RH18}
\]

The fixed factor \(Z^{-1}\) is absorbed in these comparison constants. At the integer scales \(L_j\) and \(N_j=w_j^{-5}\), including \(j=0\), this proves

\[
 \frac{\chi_G(L_j)}{L_j^{3/2}}\asymp w_j^{-1}\longrightarrow\infty,
 \qquad
 \chi_G(N_j)\asymp w_j^{-7},\qquad
 \frac{\chi_G(N_j)}{N_j^{3/2}}\asymp w_j^{1/2}
                    =N_j^{-1/10}\longrightarrow0.
 \tag{RH19}
\]

Indeed \(L_j<N_j<L_{j+1}\), so both estimates follow from the same fixed profile. Positivity and these two subsequences establish the susceptibility part of (RH4). At the valley subsequence the ratio also beats every fixed logarithmic factor. Thus no constant depending on this one covariance makes
\(\chi_G(R)\ge cR^{3/2}/(\log(2+R))^p\) eventually, for any fixed \(p\ge0\).

For all \(L_j\le R<L_{j+1}\), set \(u=Rw_j^5\). Equation (RH18) gives

\[
 \frac{\chi_G(R)}{R^{4/3}}
 \ge c w_j^{-1/3}\bigl(u^{-4/3}+u^{2/3}\bigr)
 \ge c w_j^{-1/3}\longrightarrow\infty.
 \tag{RH20}
\]

The interval index tends to infinity with \(R\), so this is an all-scale strict limit, not just a subsequence statement. The same comparison yields an upper bound useful below. Namely
\(w_j^{-7}\le R^{7/4}\) and
\(w_j^3R^2\le R^{7/4}\), the latter because \(R<L_{j+1}=w_j^{-12}\). Small bounded radii are absorbed into the constant. Also each summand of \(M\) satisfies its exponent-two sliding comparison. Consequently

\[
 \chi_G(R)\le CR^{7/4}=o(R^2),\qquad
 \chi_G(R)\le C(R/r)^2\chi_G(r)
 \quad(R\ge r\ge1).
 \tag{RH21}
\]

The constant in the sliding inequality is uniform; an exact constant one for the finite-lattice susceptibility is not asserted.

The lower MMS comparison on the order \(n^3\) sites with \(\|x\|_1\le n\) gives
\(q(n)\le C\chi_G(n)/n^3\). Applying (RH21) and the upper MMS comparison proves
\(G(x)\le C(1+\|x\|_\infty)^{-5/4}\).
There is also a classical coarse lower bound. For \(r=\|x\|_\infty\ge16\), choose \(L_j\le r<L_{j+1}\). Component \(j+1\) and (RH7) give
\(G(x)\ge c w_j^3/r\ge c/r^2\), because \(w_j^3r\ge w_j^3L_j=w_j^{-1}\ge2\). Positivity covers the finitely many smaller sites. Hence

\[
 \frac{c}{(1+\|x\|_\infty)^2}
 \le G(x)\le\frac{C}{(1+\|x\|_\infty)^{5/4}},
 \qquad G^3\in\ell^1(\mathbb Z^3).
 \tag{RH22}
\]

Summability follows by counting the order \(n^2\) sites on a shell: \(n^2n^{-15/4}\) is summable. In particular the usual real-space infrared upper bound and its vanishing amplitude \(\|x\|_\infty G(x)\to0\) hold.

Finally (RH7) gives \(K_{m_j}(x)\ge c/L_j\) throughout \(\Lambda_{L_j}\). Therefore

\[
 B_G(L_j)\ge c L_j^3(w_j/L_j)^2
                =c w_j^{-2}\longrightarrow\infty,
 \qquad
 \frac{B_G(R)}{\log(2+R)}\longrightarrow\infty.
 \tag{RH23}
\]

For the second assertion, on \(L_j\le R<L_{j+1}\) use monotonicity of the bubble and
\(\log(2+R)\le C\log(w_j^{-1})\). Thus the ratio is bounded below by
\(c w_j^{-2}/\log(w_j^{-1})\), which tends to infinity. No order estimate or uniform upper bound for \(\mathcal F_R(G)\) is needed or asserted in this proof.

## 7. Gaussian law and a bounded associated sign field

This section reuses the Gaussian and sign constructions already proved in [SC, Section 7][SC]; their general construction is not new here. Strict positive definiteness supplies consistent centered Gaussian finite-dimensional laws with covariance \(G\), hence a field \(X\). Every finite covariance matrix is nonsingular, so its density is positive everywhere.

To obtain law-level reflection positivity, take finitely many sites in a chosen positive half-space, let \(A\) be their covariance matrix and \(B\) their covariance with the reflected collection. Section 4 gives \(B\ge0\). For real coefficient vectors \(a,b\),

\[
 \mathbb E[e^{-ia\cdot X_{\rm ref}}e^{ib\cdot X_{\rm plus}}]
 =e^{-a^TAa/2}e^{-b^TAb/2}e^{a^TBb}.
 \tag{RH24}
\]

The kernel \(e^{a^TBb}\) is positive semidefinite: expand the exponential in nonnegative multiples of tensor powers of the positive semidefinite kernel \(a^TBb\). Multiplication by the two diagonal factors preserves this property. Finite linear combinations of characters are dense in the finite-dimensional Gaussian \(L^2\) space, as uniqueness of the Fourier transform of a finite signed measure shows. Cauchy–Schwarz extends the reflected form continuously to that space. This proves reflection positivity for all bounded cylinder functions, including the site-reflection case with possible coordinates on the plane.

The field is associated because all its covariance entries are nonnegative. To recall the verification, use two Gaussian copies with marginal covariance matrix \(C\) on the union of the finite coordinate sets and cross-covariance \(tC\), \(0\le t\le1\). This is a positive semidefinite block covariance, as is seen by taking \(Y=tX+\sqrt{1-t^2}X'\). For bounded smooth increasing functions with bounded derivatives, Gaussian differentiation gives

\[
 \frac{d}{dt}\mathbb E[f(X)g(Y)]
 =\sum_{i,j}C_{ij}\,
     \mathbb E[(\partial_i f)(X)(\partial_j g)(Y)]\ge0.
 \tag{RH25}
\]

The formula follows by differentiating the Gaussian characteristic function and integration by parts; its two cross-covariance blocks cancel the factor \(1/2\). Integrate from zero to one, initially short of the possibly degenerate endpoint and then by convergence. Monotone-function smoothing and bounded convergence give the inequality for bounded increasing functions.

Define \(\sigma_x=\operatorname{sign}X_x\), whose value at zero is irrelevant almost surely. This increasing local map preserves association and commutes with every coordinate reflection, so the spin law is reflection positive. It is stationary, cubic symmetric, and globally spin-flip symmetric. The positive finite Gaussian density assigns positive probability to every orthant, proving full finite-pattern support. Its two-point function is

\[
 S(x)=\mathbb E[\sigma_0\sigma_x]=\frac2\pi\arcsin G(x),
 \qquad \frac2\pi G(x)\le S(x)\le G(x).
 \tag{RH26}
\]

The bivariate formula follows by representing the standard Gaussian pair using two independent Gaussian coordinates: their angle is uniform and the total sign-disagreement sector has angle \(2\arccos G(x)\). The comparison bounds use \(u\le\arcsin u\le(\pi/2)u\) on \([0,1]\).

Increasing arcsine transfers the real MMS inequalities and coordinate monotonicity. The bounds in (RH26) compare \(\chi_S\) and \(B_S\) with \(\chi_G\) and \(B_G\) by fixed positive factors, so all susceptibility limits, the logarithmic bubble conclusion, (RH21), and the coarse pointwise bounds transfer. Furthermore, for \(0\le v\le u\le1\),
\(\arcsin u-\arcsin v\ge u-v\). Apply this to each reflected pair and use the lower bound on the second factor in (RH26). The complete ordered sum obeys

\[
 \mathcal F_R(S)\ge(2/\pi)^2\mathcal F_R(G)\ge c>0
 \quad\text{for every integer }R\ge1.
 \tag{RH27}
\]

This comparison includes the onsite factor and requires no change to the geometry.

For the Fourier infrared bound, put \(E(x)=S(x)-(2/\pi)G(x)\). The ratio
\((\arcsin u-u)/u^3\) extends continuously at zero and is bounded on \([0,1]\); hence \(0\le E(x)\le CG(x)^3\). Equation (RH22) gives \(E\in\ell^1\), so

\[
 h_S(k)=\frac2\pi h_G(k)+\widehat E(k),\qquad
 0\le h_S(k)\le C/\lambda(k)\quad\text{a.e.}
 \tag{RH28}
\]

Here \(\widehat E\) is bounded. Nonnegativity follows from the positive definiteness of the covariance \(S\); its spectral measure equals the density in the display by uniqueness of Fourier coefficients. The upper bound then follows from (RH9) and \(\lambda\le12\). This does not establish (RH13) or the axial Fourier monotonicity for \(S\), and those properties are not claimed for it.

## 8. Exact contribution and remaining Ising boundary

The prior [HS] settled the single-profile quantifier for a scalar hierarchy, while explicitly leaving the spatial reflected inequality untested. The prior [SC] supplied actual spatial and sign laws with the specified positivity properties and a calibrated native reflected functional, but its susceptibility was comparable to \(R^{3/2}\) at every large scale. Here (RH16) attaches the hierarchy to the actual massive lattice kernels, and (RH6)–(RH8), (RH14)–(RH15) prove the reflection difference and all-scale geometric lower bound directly. The mixed contribution from adjacent masses survives because \(w_{j+1}w_jL_j=1\).

It follows that the numerical lower bound on the full DCP functional, together with the spatial two-point properties listed for \(G\), does not force an eventual absolute susceptibility lower bound of order \(R^{3/2}\). There is also an associated bounded-spin law with the same failure and with the separate list of inherited properties proved for \(S\). Neither list includes a nearest-neighbor Gibbs specification, a random-current switching identity, the full GKS hierarchy, uniform conditional finite energy, or a sharpness inequality for a temperature-dependent family. Full finite-pattern support does not supply these omitted properties. No assertion is made that the physical Ising correlation has these peaks or valleys, or that every input available for it reduces to this enumerated system.

The original [RM] derives a positive continuum mass representation and consequences for susceptibility-normalized tangents from its stated arbitrary-tangent theorem. Its representation argument was read for scope and deduplication; neither that upstream theorem nor its application to the physical model is an input here. A continuum positive mass representation by itself does not perform the native lattice difference estimate (RH8). The exact constant-one limiting scale comparisons discussed there are also distinct from the coarse finite-scale comparison proved in (RH21).

This result identifies a limitation of the specified inputs. It proves neither the requested all-scale susceptibility lower bound for the actual critical model nor a uniform Ward closure, higher-point convergence, non-Gaussian continuum limit, or conformal covariance. The full original target remains unresolved.

## 9. Sources and reading record

The following immutable repository manuscripts were directly read in full and are the complete repository source set for this bounded construction. Their canonical bytes, Git blob hashes, and SHA-256 hashes are retained separately for review.

| Label | Immutable manuscript and adopted scope | Git blob |
|---|---|---|
| [RF] | Own B12, `work/batch12-spatial-reflected-flux.md`, commit `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`; exact geometry, distinction between a constant functional lower bound and a bubble fraction, and the positive-quadratic repair of off-axis spectral shorthand. Its actual-model equivalence theorem is not applied to the auxiliary field. | `df044e200fd35380c63274fa5fb520b822b7a199` |
| [SC] | Own B12, `work/batch12-spatial-spectral-endpoint.md`, same commit; resolvent RP, heat-kernel MMS, and Gaussian/sign law transfers. Its fractional-power calibration has no vanishing susceptibility valleys. | `b8f5eacc2a47ce978b6407e3f00adc01cdd7f63e` |
| [HS] | Own B23, `work/batch23-fixed-hierarchy.md`, commit `2a9b9ecdc6beac08f1381fe39676c4357a057a30`; the exact fixed weights, lengths, head/tail estimates, peaks, valleys, and strict-growth bookkeeping. | `8a23ea07903d39eade6b06b5e652b42b88d74487` |
| [RM] | Original unit, `work/radial-mass-representation.md`, commit `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`; scope and deduplication only. Its upstream arbitrary-tangent proof is not adopted. | `a5bf0eb4a3ad38b1835aa7789ff63db8a3090be2` |

The primary [DCP] version was directly checked for its reflection and cube conventions, Definition 1.1, Theorem 1.2 with (1.12), and the distinct scalar consequence Theorem 1.3 with its proof through (1.19). Its full random-current proof and its Griffiths–Simon extension are not inputs here. The off-axis measure shorthand in that scalar proof is not used: the new lower estimate is the exact positive heat-kernel identity (RH6).

This is targeted deduplication against the four fully read repository sources, not a repository-wide or literature-wide novelty search. The resolvent, Poisson, and Gaussian-sign constructions are standard; the claimed bounded addition is their explicitly checked hierarchical spatial realization and native reflected lower bound with the stated susceptibility valleys. No mathematical program, floating-point computation, fit, or enumeration was used. Author derivation and source reading are not independent review.

Canonical source hashes and the detailed reading scope are recorded in the [source ledger](../input/batch25-reflected-hierarchy-ledger.md).

[DCP]: https://arxiv.org/html/2404.05700v2
[RF]: https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-spatial-reflected-flux.md
[SC]: https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-spatial-spectral-endpoint.md
[HS]: https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch23-fixed-hierarchy.md
[RM]: https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md
