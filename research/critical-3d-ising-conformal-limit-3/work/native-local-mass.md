# A strict local mass in the critical DLR decomposition

Written 2026-10-12, from batch baseline `10ca00b7`. The complete [entry](../ENTRY.md) was reread. This note concerns the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with its original unit interaction and inverse temperature \(\beta=\beta_c\).

An exact regrouping of the single-site conditional identity gives

\[
\boxed{(I-\alpha A)G=\kappa\delta_0+R,
\qquad R(x)\ge c_0G(x)^3,
\qquad 0<\alpha<\frac16.}
\tag{1}
\]

Here \((Ah)(x)=\sum_{i\in\{\pm e_1,\pm e_2,\pm e_3\}}h(x-i)\), and \(\alpha\) is an explicit combination of local two- and four-spin moments. Thus \(m_{\rm loc}=1-6\alpha>0\). This is a coefficient in the displayed local decomposition, **not** the physical inverse correlation length or a positive spectral gap of the critical covariance. The nonlinear remainder retains the critical singularity. Neither the sign of the Coulomb amplitude \(A_c\) nor the anomalous normalization is determined.

## Adopted input

The six-neighbor Walsh expansion and the single-site DLR identity are classical; their coefficients are recorded in [the local odd-source note, equation (38)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-odd-cluster-source-channel.md#9-a-local-dlr-constraint-on-the-response-functional). The present deduction uses the following already adopted inputs:

* The rigorous critical transmission bound \(\tanh\beta_c<1/4\), proved using the correctly normalized infrared theorem and an exact Watson-integral certificate in [multi-port-budget.md, MP2–MP7](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/multi-port-budget.md#2-a-strict-critical-transmission-bound-with-the-original-normalization).
* The zero-field mixed sixth-cumulant sign \(U_6\ge0\), including repeated physical labels, from [the sixth-Ursell note, Section 2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md#2-the-inherited-replica-sign-mechanism-with-the-required-charges). This is the same narrow sixth-order input used in [collective thermal response](collective-thermal-response.md#source-sensitive-thermal-upper-bound), not a general higher-cumulant monotonicity claim.
* GKS, GHS in nonnegative fields, and the native pointwise infrared bound \(G(x)\le C/(1+|x|_2)\). The pinned-GHS mechanism is the one used in [the original pinned certificate](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/pinned-ghs-macroscopic-defect.md); its short application, including the repeated-label case needed here, is given below.

The new steps are the exact cumulant regrouping, its positive cubic remainder, and the strict inequality \(6\alpha<1\). The previous DLR-score covariance and its positive local noise mass are different statements; neither is re-proved here.

## Exact coefficient and contact

Write \(\mathcal N=\{\pm e_1,\pm e_2,\pm e_3\}\), \(\sigma_B=\prod_{i\in B}\sigma_i\), and

\[
m_0=E[\sigma_0\mid\sigma_{\ne0}]
=\tanh\!\left(\beta\sum_{i\in\mathcal N}\sigma_i\right),
\qquad \kappa=E(1-m_0^2)>0.
\tag{2}
\]

Put \(z=\tanh(2\beta)\), \(u=z^2\). The exact expansion is

\[
m_0=c_1\sum_{|B|=1}\sigma_B
    +c_3\sum_{|B|=3}\sigma_B
    +c_5\sum_{|B|=5}\sigma_B,
\tag{3}
\]

where every subset is of \(\mathcal N\), and

\[
c_1=\frac{z(1+3u+u^2)}{2(1+u)(1+3u)},\qquad
c_3=-\frac{z^3}{4(1+3u)},\qquad
c_5=\frac{z^5}{2(1+u)(1+3u)}.
\tag{4}
\]

Permutation symmetry and oddness leave just these three coefficients. Evaluating (3) at configurations with six, five, and four positive neighbors gives the three equations with coefficient rows \((6,20,6)\), \((4,0,-4)\), and \((2,-4,2)\), and right sides \(\tanh(6\beta)\), \(\tanh(4\beta)\), and \(\tanh(2\beta)\). Solving gives (4).

Let \(U_j\) denote the ordinary joint cumulant of \(j\) formal spin labels. Formal labels are retained when physical sites coincide. Grouping a moment partition by the block containing its distinguished label \(x\) gives, for a three-element set \(B\),

\[
E[\sigma_x\sigma_B]
=\sum_{i\in B}G(x-i)E\sigma_{B\setminus\{i\}}
 +U_4(x,B),
\tag{5}
\]

and, for a five-element set \(B\),

\[
E[\sigma_x\sigma_B]
=\sum_{i\in B}G(x-i)E\sigma_{B\setminus\{i\}}
 +\sum_{\substack{C\subset B\\|C|=3}}
 U_4(x,C)E\sigma_{B\setminus C}
 +U_6(x,B).
\tag{6}
\]

Zero field removes the odd cumulant blocks. These are labelled moment–cumulant identities, so they remain valid for \(x\in B\); one must not remove repeated physical labels before forming the cumulants.

For any \(i\in\mathcal N\), define

\[
\alpha=
c_1+c_3\sum_{\substack{B\subset\mathcal N\setminus\{i\}\\|B|=2}}E\sigma_B
    +c_5\sum_{\substack{B\subset\mathcal N\setminus\{i\}\\|B|=4}}E\sigma_B.
\tag{7}
\]

Cubic symmetry makes this independent of the chosen neighbor. For \(|B|=3\), set

\[
d_B=c_3+c_5\sum_{\substack{C\subset\mathcal N\setminus B\\|C|=2}}E\sigma_C,
\qquad
R(x)=\sum_{\substack{B\subset\mathcal N\\|B|=3}}d_BU_4(x,B)
     +c_5\sum_{\substack{B\subset\mathcal N\\|B|=5}}U_6(x,B).
\tag{8}
\]

Inserting (5)–(6) into (3) proves \(E[\sigma_xm_0]=\alpha(AG)(x)+R(x)\). Conditional expectation supplies the exact contact identity

\[
E[(\sigma_0-m_0)\sigma_x]=\kappa\mathbf1_{\{x=0\}}.
\tag{9}
\]

For \(x\ne0\), the second spin is measurable in the conditioning. At \(x=0\), \(E\sigma_0m_0=Em_0^2\), giving the stated \(\kappa\). Thus

\[
G(x)-\alpha(AG)(x)=\kappa\mathbf1_{\{x=0\}}+R(x)
\tag{10}
\]

holds at every lattice site, including the origin and all six neighbors. It has no omitted finite-core error. Each local identity first holds in a finite free box containing the relevant sites and full origin star; bounded spin moments then pass to the prescribed infinite-volume state.

## Positive nonlinear remainder

The adopted transmission bound gives

\[
0<z<\frac8{17},\qquad 0<u< u_*:=\frac{64}{289}<\frac14.
\tag{11}
\]

GKS and \(G\le1\) yield

\[
\alpha\ge c_1+10c_3
=\frac{z(1-2u-4u^2)}{2(1+u)(1+3u)}>0.
\tag{12}
\]

The last numerator is positive for \(0\le u\le1/4\). The fourth moments in (7) are nonnegative, so discarding them is legitimate.

Any two distinct vertices of \(\mathcal N\) belong to the same lattice parity class. Condition on the other parity class in finite free boxes. The two spins are conditionally independent, and each conditional mean has absolute value at most \(\tanh(6\beta)\). Free exhaustion therefore gives

\[
0\le E\sigma_i\sigma_j\le\tanh^2(6\beta)
\qquad(i,j\in\mathcal N,\ i\ne j).
\tag{13}
\]

There are three pairs in \(\mathcal N\setminus B\), so

\[
-d_B\ge d_*:=-c_3-3c_5\tanh^2(6\beta)
=\frac{z^3P(u)}{4(1+u)(1+3u)^3}>0,
\tag{14}
\]

\[
P(u)=1+7u-39u^2-27u^3-6u^4.
\tag{15}
\]

For the displayed identity, use \(\tanh(6\beta)=z(3+u)/(1+3u)\). Positivity requires no simulated critical parameter: \(P''(u)=-78-162u-72u^2<0\), while

\[
P(0)=1,\qquad
P(u_*)=\frac{2301236801}{6975757441}>0.
\tag{16}
\]

Concavity places \(P\) above its positive endpoint chord throughout \([0,u_*]\).

For any three distinct sites \(a,b,c\), pin \(\sigma_x=+1\). In finite volume this leaves a ferromagnet with nonnegative fields. Spin-flip symmetry of the unpinned state and the definition of the conditional third cumulant give

\[
\kappa_3^{x+}(\sigma_a,\sigma_b,\sigma_c)
=U_4(x,a,b,c)+2G(x-a)G(x-b)G(x-c)\le0.
\tag{17}
\]

If \(x\) is one of the three sites, its pinned spin is constant and the left side is zero; the same formula follows directly from \(\sigma_x^2=1\). Thus the bound includes every contact occurring in (8). The usual GHS inequality applies otherwise. Passing finite local moments proves (17) in the critical state.

Combine (14), (17), and the adopted repeated-label sign \(U_6\ge0\). With \(\rho=G(e_1)>0\), GKS also gives \(G(x-i)\ge\rho G(x)\) for each \(i\in\mathcal N\). The twenty triples in (8) consequently imply

\[
\boxed{R(x)\ge
2d_*\sum_{\substack{B\subset\mathcal N\\|B|=3}}
       \prod_{i\in B}G(x-i)
\ge40d_*\rho^3G(x)^3.}
\tag{18}
\]

All terms are from the original critical law. In particular the positive forcing in (10) is valid globally, not only outside the origin star.

## Strict local mass

Let \(P_{\rm rw}=A/6\) be the simple-random-walk transition operator. Positivity in (10) permits iteration without an inverse-operator assumption:

\[
G\ge\sum_{n=0}^{M}\alpha^nA^n(\kappa\delta_0+R)
\qquad(M\ge0).
\tag{19}
\]

If \(6\alpha>1\), evaluate (19) at zero and retain the even return times of the contact source. The elementary three-dimensional return bound \(P_{\rm rw}^{2n}(0,0)\ge c(n+1)^{-3/2}\) makes the sum diverge, contradicting \(G(0)=1\). For example, that return bound follows by restricting the Fourier integral of \([(\cos k_1+\cos k_2+\cos k_3)/3]^{2n}\) to \(|k|_2\le n^{-1/2}\). Hence \(6\alpha\le1\).

Suppose equality holds. Set

\[
\Gamma(x)=\sum_{n\ge0}P_{\rm rw}^n(0,x).
\tag{20}
\]

The standard cubic-walk Green estimate gives \(\Gamma(x)\ge c/(1+|x|_2)\). Only this lower bound is needed: the local central-limit lower bound \(P_{\rm rw}^n(0,x)\ge c n^{-3/2}\) for \(n\asymp |x|_2^2\) of the correct parity, obtained from the walk's multinomial formula and Stirling bounds, yields it by summation.

Monotone convergence in (19) now gives

\[
G\ge\kappa\Gamma+\Gamma*R.
\tag{21}
\]

In particular \(G(y)\ge c/(1+|y|_2)\). Equation (18) improves the forcing to \(R(y)\ge c/(1+|y|_2)^3\). For \(r=|x|_2\ge4\), retain only \(|y|_2\le r/2\) in (21). On this set \(\Gamma(x-y)\ge c/r\), so

\[
G(x)\ge\frac c r\sum_{|y|_2\le r/2}\frac1{(1+|y|_2)^3}
\ge c'\frac{\log r}{r}.
\tag{22}
\]

This contradicts the native pointwise infrared upper bound. Equality is impossible, proving \(0<\alpha<1/6\) and (1).

## Remaining spectral question

Since \(m_{\rm loc}>0\), \(I-\alpha A=m_{\rm loc}I+\alpha(6I-A)\) has a bounded positive inverse on bounded functions. Equation (10) is therefore also the exact massive-kernel representation

\[
G=(I-\alpha A)^{-1}(\kappa\delta_0+R).
\tag{23}
\]

The local remainder is bounded, so this inverse and its convergent Neumann series are legitimate. Criticality persists because \(R\) is spatially extended and not summable: summing the nonnegative series in (23), a finite \(\sum_xR(x)\) would imply finite critical susceptibility.

The established [fixed-shift correlation ratio](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-odd-field-projection.md#single-spins-and-translations) gives the sharper interpretation

\[
\frac{R(x)}{G(x)}
=1-\alpha\sum_{i\in\mathcal N}\frac{G(x-i)}{G(x)}
\longrightarrow m_{\rm loc}>0.
\tag{24}
\]

Thus the fused fourth- and sixth-cumulant channel in (8) carries the leading long-distance spin response. Its positivity and cubic lower bound do not control the centered remainder in (24), a low-energy spectral tail, or an anomalous power and amplitude. The positive local coefficient in (1) must not be identified with the physical mass studied through the critical axis Stieltjes representation. No additional independent review was organized, and no completion of the full scaling-limit target is asserted.
