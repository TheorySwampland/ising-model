# Spatial anti-concentration as a uniform susceptibility growth condition

Unit: Ising 3.3.6. Batch 11. Date: 2026-10-09, Asia/Shanghai. Developer: spatial contributor. Status: complete mathematical draft, ready for a separate nonparticipant review. This manuscript characterizes the still-unproved spatial condition for the original critical model; it does not assume that condition holds.

## 1. The exact equivalence

Let \(G(x)=E_{\mu_{\beta_c}^{\rm f}}(\sigma_0\sigma_x)\) be the prescribed critical nearest-neighbour Ising two-point function on the full cubic lattice. Write

\[
\chi(R)=\sum_{|x|\le R}G(x),\qquad
B(R)=\sum_{|x|\le R}G(x)^2,\qquad
\nu_R(x)=\frac{G(x)\mathbf1_{\{|x|\le R\}}}{\chi(R)}.
\tag{HG1}
\]

All balls use Euclidean norm and \(R\) is any real number at least one. Put

\[
\chi_n=\chi(2^n),\qquad B_n=B(2^n),\qquad
h_n=\frac{\chi_n^2}{2^{3n}},\qquad
H_n=\sum_{j=0}^n h_j,\qquad n\ge0.
\tag{HG2}
\]

The following properties are equivalent; each assertion has its own finite constants, independent of its scale variables:

1. The diagonal information coefficient for the original full Gaussian source can be kept uniformly positive as its scale grows, optimizing over all finite observer sets and admissible diagonal strengths as in (GO2)–(GO3) of the [global-observer manuscript](batch11-spatial-global-observers.md).
2. There is \(K<\infty\) such that
   \[
   B(R)\le K\frac{\chi(R)^2}{R^3}\qquad(R\ge1).
   \tag{HG3}
   \]
   Equivalently, \(\sum_x\nu_R(x)^2\le C/|I_R|\) uniformly in \(R\).
3. There are \(c_g>0\) and \(\varepsilon>0\) such that
   \[
   \boxed{
   \frac{\chi(R)}{\chi(r)}
   \ge c_g\left(\frac{R}{r}\right)^{3/2+\varepsilon}
   \quad\hbox{for every }1\le r\le R.
   }
   \tag{HG4}
   \]
4. There are an integer \(J\ge1\) and \(\eta>0\) such that, with \(L=2^J\),
   \[
   \chi(LR)\ge (1+\eta)L^{3/2}\chi(R)
   \qquad(R\ge1).
   \tag{HG5}
   \]

It is equivalent to impose the displayed conditions only beyond a fixed finite starting scale, changing the constants and, in property 4, if necessary increasing \(J\). Positivity of \(\chi\), its finite values on bounded intervals, and the estimates below justify these changes.

The quantifier over both \(r\) and \(R\) in (HG4) is essential to the theorem. It is a relative growth condition at all pairs of scales. An absolute lower bound \(\chi(R)\ge cR^{3/2+\varepsilon}\), or the mere existence of an exponent greater than \(3/2\), is not substituted for (HG4). No implication from either weaker formulation is asserted here.

The main technical result is a deterministic comparison for the actual two-point function:

\[
\boxed{B_n\asymp H_n=\sum_{j=0}^n\frac{\chi(2^j)^2}{2^{3j}}.}
\tag{HG6}
\]

Its proof requires no correlation exponent. One direction uses only nonnegativity and counting; the other uses the classical MMS comparison in its stated direction. A finite-series argument then turns (HG6) into the uniform strict growth in (HG4).

## 2. The cumulative-mass Hardy estimate

Let

\[
E_0=\{x:|x|\le1\},\qquad
E_j=\{x:2^{j-1}<|x|\le2^j\}\quad(j\ge1),
\]

\[
a_j=\sum_{x\in E_j}G(x),\qquad
b_j=\sum_{x\in E_j}G(x)^2.
\]

The elementary lattice point bound gives \(|E_j|\le C2^{3j}\). Therefore

\[
\frac{\chi_k}{2^{3k/2}}
=\sum_{j=0}^k\frac{a_j}{2^{3k/2}}
\le C\sum_{j=0}^k2^{-3(k-j)/2}\sqrt{b_j}.
\tag{HG7}
\]

Set \(q_\ell=2^{-3\ell/2}\), \(\ell\ge0\), and \(Q=\sum_{\ell\ge0}q_\ell<\infty\). Weighted Cauchy–Schwarz gives

\[
\left(\sum_{j=0}^kq_{k-j}\sqrt{b_j}\right)^2
\le Q\sum_{j=0}^kq_{k-j}b_j.
\]

Summing over \(0\le k\le n\), and interchanging finite sums,

\[
H_n\le CQ\sum_{j=0}^n b_j\sum_{k=j}^nq_{k-j}
\le CQ^2\sum_{j=0}^n b_j
=CQ^2B_n.
\tag{HG8}
\]

This direction is valid for every nonnegative function on the lattice; neither positive definiteness nor monotonicity was used.

For the reverse direction, use the MMS consequence

\[
G(x)\le C\frac{\chi(|x|)}{|x|^3},\qquad |x|\ge1.
\tag{HG9}
\]

For exact provenance, this is derived from Aizenman–Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Proposition 5.1, (5.3), whose statement and surrounding reflection argument were read in full. Its direction is
\(G(\|x\|_1e_1)\le G(x)\le G(\|x\|_\infty e_1)\), and the axial sequence is decreasing. For \(m=\|x\|_\infty\), all \(|y|\le |x|/3\) satisfy \(\|y\|_1\le m\), hence \(G(y)\ge G(me_1)\ge G(x)\). Summing over that smaller ball gives (HG9). This is also the independently displayed step (GO16) in the companion manuscript; it is repeated here to keep the growth proof complete. No rotational invariance is assumed.

For \(x\in E_j\), \(j\ge1\), (HG9) gives

\[
G(x)\le C\frac{\chi_j}{2^{3j}}.
\]

It follows that

\[
b_j\le
\left(\sup_{x\in E_j}G(x)\right)a_j
\le C\frac{\chi_j^2}{2^{3j}}=Ch_j.
\tag{HG10}
\]

At \(j=0\), nonnegativity gives \(b_0\le a_0^2=h_0\). Summing (HG10) proves \(B_n\le CH_n\). Together with (HG8), this proves (HG6).

## 3. Anti-concentration forces strict relative growth

Suppose first that (HG3) holds. Equations (HG8) and (HG3) give a constant \(K_*>1\) such that

\[
H_n\le K_*h_n\qquad(n\ge0).
\tag{HG11}
\]

The constant can always be enlarged to exceed one. Since \(H_n-H_{n-1}=h_n\),

\[
H_{n-1}\le(1-K_*^{-1})H_n\qquad(n\ge1).
\]

Let

\[
q=(1-K_*^{-1})^{-1}>1,\qquad
\varepsilon=\frac12\log_2 q>0.
\]

For every \(n\ge m\ge0\), iteration gives

\[
h_n\ge\frac{H_n}{K_*}
\ge\frac{q^{n-m}H_m}{K_*}
\ge\frac{q^{n-m}h_m}{K_*}.
\]

Taking square roots yields

\[
\boxed{
\chi_n\ge K_*^{-1/2}
2^{(3/2+\varepsilon)(n-m)}\chi_m
\quad(n\ge m\ge0).
}
\tag{HG12}
\]

This argument uses the entire cumulative square-mass history. It does not follow just by comparing the total masses at one pair of neighboring scales.

To pass from dyadic radii to all real radii, fix \(1\le r\le R\), take \(n=\lfloor\log_2R\rfloor\), \(m=\lceil\log_2r\rceil\), and put \(p=3/2+\varepsilon\). If \(n\ge m\), monotonicity of the cumulative mass and \(2^{n-m}\ge R/(4r)\) give

\[
\chi(R)\ge\chi_n
\ge K_*^{-1/2}4^{-p}(R/r)^p\chi_m
\ge K_*^{-1/2}4^{-p}(R/r)^p\chi(r).
\]

If \(n<m\), then \(R/r<4\), so \(\chi(R)\ge\chi(r)\) supplies the same assertion with a suitable smaller constant. This proves (HG4) with constants uniform over all real scale pairs.

The same proof applies when (HG3) is known only for \(R\ge R_0\): use (HG11) and its recursion above the corresponding dyadic starting index, then absorb the finitely many smaller dyadic masses into the constants. Thus there is no implicit assertion that only the very largest radius in a scale pair is constrained.

## 4. Strict relative growth suffices for anti-concentration

Conversely, suppose (HG4) holds. At dyadic radii it implies

\[
h_j\le c_g^{-2}2^{-2\varepsilon(n-j)}h_n
\qquad(0\le j\le n).
\]

Consequently

\[
H_n\le
\frac{c_g^{-2}}{1-2^{-2\varepsilon}}h_n.
\tag{HG13}
\]

By (HG6), \(B_n\le Ch_n\). For \(2^n\le R<2^{n+1}\), the retained positive-definite mass comparison, [SP4](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-spatial-response-bridge.md), applied to \(G^2\) gives \(B(R)\le B(2^{n+1})\le C B_n\). Hence

\[
B(R)\le C\frac{\chi_n^2}{2^{3n}}
\le 8C\frac{\chi(R)^2}{R^3}.
\]

This proves (HG3) for all real \(R\ge1\). If (HG4) is instead assumed only for \(R\ge r\ge R_0\), the finitely many early terms of \(H_n\) are bounded by a constant times its first permitted term; the same growing lower ratio absorbs them into (HG13). Bounded radii can again be covered by changing the constant.

To compare (HG4) and (HG5), first choose a sufficiently large integer \(J\) that \(c_g2^{J\varepsilon}>1\). Equation (HG4) with \(r=R\) and the larger radius \(2^JR\) gives (HG5), with \(\eta=c_g2^{J\varepsilon}-1>0\).

Conversely, suppose (HG5) holds and put

\[
p=\frac32+\log_L(1+\eta)>\frac32.
\]

For \(1\le r\le R\), choose \(k=\lfloor\log_L(R/r)\rfloor\ge0\). Iterating (HG5) and then using \(\chi(R)\ge\chi(L^kr)\) gives

\[
\chi(R)\ge (1+\eta)^kL^{3k/2}\chi(r)
=L^{pk}\chi(r)
\ge L^{-p}(R/r)^p\chi(r).
\tag{HG14}
\]

Thus (HG4) follows, including the cases with \(R/r<L\). This establishes the stated equivalence of the relative-growth formulations without an exponent-existence assumption.

## 5. Returning to the actual observation problem

The companion [global optimization theorem](batch11-spatial-global-observers.md), GO5, and the earlier Gaussian/mass comparisons give

\[
\sup_{\substack{I\ {\rm finite}\\M\preceq I}}A(I,u)
\asymp
\frac{\lambda_R^2}{R^3B(2R)}
\asymp\frac{\chi(R)^2}{R^3B(R)}.
\tag{HG15}
\]

The original-ball uniform construction achieves the same order. Equation (HG15) proves the equivalence between properties 1 and 2. The version using \(|I_R|\sum_x\nu_R(x)^2\) is the same statement because \(|I_R|\asymp R^3\). Uniform positivity only for sufficiently large \(R\) is equivalent: \(\lambda_R\ge1\), \(R\) is bounded below by one, and \(B(2R)\) is bounded above on every bounded interval.

The exact trace-budget theorem in the companion manuscript adds a separate constraint. A positive diagonal signal, if the equivalent growth conditions are eventually proved, still requires a trace diverging at least linearly in \(R\); the bounded-trace thermal special case cannot supply it. No part of the present equivalence supplies the unproved even-response or fourth-deficit lower bridge.

One consequence of (HG3), conditional on its truth, is worth distinguishing from mere bubble divergence. Ordinary Cauchy–Schwarz gives \(h_n\le C B_n\), while (HG3) gives the opposite comparison. Thus (HG12) also implies, after the same interpolation in real radii,

\[
B(R)\ge c(R/r)^{2\varepsilon}B(r)
\qquad(1\le r\le R)
\tag{HG16}
\]

for some \(\varepsilon>0\). In particular, this route to a nonvanishing coefficient entails a positive-power bubble growth estimate. The known divergence of the bubble diagram by itself supplies no such uniform relative estimate.

## 6. Scope and research consequences

The newly proved result is the equivalence, not the truth of any one of its four assertions for the actual critical Ising function. No fixed \(\varepsilon>0\) or \(c_g>0\) satisfying (HG4) has been obtained here. The sharp two-point lower bound discussed in Batch 10 has not been rerun and is not claimed to close (HG4).

A growth estimate on some chosen scales, even if those scales occupy a positive logarithmic density, cannot simply be inserted into (HG11) or (HG13), whose quantifiers cover the entire scale history. Such a route would require additional estimates controlling the intervening ranges. This is a statement of the missing hypothesis, not a dismissal of work on selected regular scales; no unreviewed peer theorem is adopted.

The rigorous target for this spatial coefficient is therefore a uniform expansion of the actual truncated susceptibility strictly faster than \(R^{3/2}\) in the relative sense (HG4), or the equivalent fixed-dilation condition (HG5). If it were established, uniform diagonal observers on the original source ball would already suffice at the coefficient level. Changing the finite observer geometry cannot improve that level, by GO5. The remaining physical task would still be to turn it into a fourth-deficit lower bound by a valid source response estimate.

All sources and full Gaussian normalizations retain their original prescriptions. The proof uses no formal continuum CFT, no assumed two-sided power envelope, and no unproved equality of different infinite-volume states. It establishes no pure-power field normalization, full-mesh scaling limit, non-Gaussian continuum law, OS reconstruction package, or full Möbius covariance. Those remain the original unit's completion requirements.
