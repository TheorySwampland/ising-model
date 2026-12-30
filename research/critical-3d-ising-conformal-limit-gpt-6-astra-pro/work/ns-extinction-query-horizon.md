# P24: a susceptibility-scale raw query horizon

2026-10-08 UTC (2026-10-09 Asia/Shanghai). Unit Ising 3.3.1. Authors: root and `p24_cut`. This is a new synthesis of the frozen P24 [component-clock interface](ns-extinction-component-clock.md) (HR), the published Ising 3.3.3 [complete-component containment](https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md) (CT), and the existing original component-visit identity. It is a candidate for independent whole-manuscript review. No original O1–O5 obligation is closed.

The new bound is for the **number of raw queries**, on the susceptibility scale of the original full Gaussian source. It has two distinct laws. In the extinction-weighted selected-query law, it controls the original prefix through the distinguished query. Under the ordinary unweighted original law, a separate direct argument controls the entire ordinary stop. It does not control the completed ordinary stopping time under the extinction-weighted law, and it does not pay the remaining source-response comparison into terminal capture.

## 1. Established critical laws and normalization

Work in the actual infinite critical nearest-neighbor, zero-field, free Ising state on \(\mathbb Z^3\), with all present couplings equal to the exact \(\beta_c\). For every real \(L\ge L_0\), define
\[
w_L(x)=e^{-|x|_2^2/(2L^2)},\qquad
F_L(x)=\sum_yw_L(y)G(x-y),\qquad
\Theta_L=F_L(0),\qquad
V_L=\sum_xw_L(x)F_L(x),\qquad
\delta_L=-\frac{\kappa_4(M_{w_L})}{2V_L^2}.
\tag{QH1}
\]
Here \(L_0\ge2\) is a fixed model threshold large enough for CT3. Put \(Q_r=\{x:|x|_\infty\le r\}\), with real radii interpreted on the lattice. None of these scales is restricted to SQ, and no critical power law is assumed.

The original law \(\mu_L\) is precisely SP's single sourced-plus-vacuum NS experiment. Its ordered physical pair has mass \(w_L(a)w_L(b)G(a-b)/V_L\), every queried edge reveals both parities under the fixed original rule, and \(\tau\) is its completed ordinary number of queries. Repeated physical labels remain present and give the empty ordinary trace. Let
\[
l_L=E_{\mu_L}\ell_\beta\le\delta_L,\qquad
m_L=2-2\delta_L+l_L.
\tag{QH2}
\]
The nonnegative first-colour response at zero-based query index \(k\) is \(\mathcal L_{1,k}\), with total normalized mean \(m_L\), as proved in SE/KS.

Use exactly HR3's four-mark changed-current finite measure \(\mathfrak N_L\), with unchanged normalization \(V_L^{-2}\), changed sources \((a\triangle b\triangle x\triangle y,\varnothing)\), and the original nominal \((a\triangle b,\varnothing)\) charge rule. Let \(\mathsf K\) denote killing and let \(\kappa\) be the positive number of queries through the killing query. HR's adopted same-colour sector identity gives
\[
\mathsf K=B\mathbin{\dot\cup}(\mathsf K\cap\mathsf A),\qquad
\mathfrak N_L(B)=2(1-\delta_L),\qquad
\mathfrak N_L(\mathsf K\cap\mathsf A)=l_L.
\tag{QH3}
\]
Here \(B\) is the union of the two alternative split-pairing sectors, and \(\mathsf A\) puts all four marks in one complete positive component. On \(B\), write \(C_a,C_b\) for the two disjoint complete components containing the original nominal roots. These laws and the finite lifetimes already exist at each fixed real \(L\) by the credited KS/HR passage; no infinite partition quotient is introduced here.

The exact original component law is \(Q^{\rm aug}_{w_L}\). The specific inherited inputs needed below are
\[
Q^{\rm aug}_{w_L}(C\not\subset Q_{ML})\le\frac{C_{\rm CT}}M
\quad(M\ge4),
\qquad
G(z)\le\frac{C\Theta_L}{L^2(1+|z|_\infty)}
\quad(|z|_\infty\ge L),
\tag{QH4}
\]
and
\[
0\le F_L(z)\le\Theta_L,\quad
cL^3\Theta_L\le V_L\le CL^3\Theta_L,\quad
Q^{\rm aug}_{w_L}(z\in C)=\frac{F_L(z)^2}{V_L}.
\tag{QH5}
\]
The first two lines are CT3–CT9 at all real scales. The last identity is the existing same-law complete-component one-visit formula EP3, also recorded with its diagonal in CT14. CT15's separate SQ covariance-deletion estimate is not an input. The complete [CT review](https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-component-containment-and-reflected-hilbert-tails.md) retains the actual primary MMS/ADC scope behind QH4.

## 2. Gaussian potential decay and the local occupation account

First prove the following deterministic consequence of QH4–QH5:
\[
\boxed{\qquad
F_L(z)\le\frac{C\Theta_LL}{L+|z|_\infty}
\quad\text{for all }z\in\mathbb Z^3,
\qquad}
\tag{QH6}
\]
uniformly for real \(L\ge L_0\). If \(r=|z|_\infty\le2L\), this follows from \(F_L\le\Theta_L\), changing the constant by at most three. Suppose \(r>2L\).

For \(|z-y|_\infty<L\), the Gaussian coefficient obeys \(w_L(y)\le e^{-r^2/(8L^2)}\). Also
\(\chi_{\lceil L\rceil}\le C\Theta_L\): throughout that cube the Gaussian is bounded below by a fixed positive constant, since \(\lceil L\rceil/L\le2\). Thus the near contribution to \(F_L(z)\) is at most
\[
C\Theta_L e^{-r^2/(8L^2)}
\le\frac{C\Theta_LL}{L+r}.
\tag{QH7}
\]
This uses a susceptibility sum, not a bound by the number of lattice sites.

On the remaining region \(|z-y|_\infty\ge L\), QH4 gives
\[
G(z-y)\le\frac{C\Theta_L}{L^2(L+|z-y|_\infty)}.
\]
To bound the convolution, put
\[
I_L(z)=\sum_y\frac{w_L(y)}{L+|z-y|_\infty}.
\]
When \(|y|_\infty\le r/2\), the denominator is at least \(L+r/2\), so the sum is at most \(CL^3/(L+r)\). For \(|y|_\infty>r/2\), split the Gaussian exponent in half:
\[
w_L(y)\le e^{-r^2/(16L^2)}e^{-|y|_2^2/(4L^2)}.
\]
The denominator is at least \(L\), and the remaining Gaussian sum is at most \(CL^3\). Consequently
\[
I_L(z)\le\frac{CL^3}{L+r}
+CL^2e^{-r^2/(16L^2)}
\le\frac{CL^3}{L+r}.
\tag{QH8}
\]
Multiplying QH8 by \(C\Theta_L/L^2\), then adding QH7, proves QH6. No term \(L^3/\Theta_L\), no lower susceptibility exponent, and no shifted-source normalizer enter this calculation.

There are at most \(C(n+1)^2\) sites on the sup-norm shell of integer radius \(n\). Since \(L\ge1\), QH6 gives, for every \(M\ge1\),
\[
\begin{aligned}
\sum_{z\in Q_{ML}}F_L(z)^2
&\le C\Theta_L^2L^2
\sum_{0\le n\le\lfloor ML\rfloor}
\frac{(n+1)^2}{(L+n)^2}\\
&\le C\Theta_L^2L^3 M.
\end{aligned}
\tag{QH9}
\]
The one-visit formula and the original variance comparison therefore give
\[
E_{Q^{\rm aug}_{w_L}}|C\cap Q_{ML}|
\le C M\Theta_L.
\tag{QH10}
\]
This is a local first moment. It does not assert that the whole critical component has a finite mean size.

## 3. The changed killed count and the original selected prefix

The exact transported marginal HR9, applied separately to \(C_a\) and \(C_b\), gives
\[
\mathfrak N_L\!\left(B\cap\{C_a\cup C_b\not\subset Q_{ML}\}\right)
\le4Q^{\rm aug}_{w_L}(C\not\subset Q_{ML})
\le\frac{4C_{\rm CT}}M.
\tag{QH11}
\]
These two components need not be independent. Each marginal comparison has its factor two because \(B\) has two alternative arrangements of the target marks.

Let \(N_{M,L}\) count the charged origins in \(Q_{ML}\) through the killing query. The inherited HR16 bound with \(h=\mathbf1_{Q_{ML}}\), followed by QH9 and QH5, yields
\[
\int_B N_{M,L}\,d\mathfrak N_L
\le\frac{24}{V_L}\sum_{z\in Q_{ML}}F_L(z)^2
\le C M\Theta_L.
\tag{QH12}
\]
All origins of the nominal killed history lie in \(C_a\cup C_b\). On the complement of QH11's escape event, \(N_{M,L}=\kappa\). Thus Markov's inequality gives, for \(s>0\),
\[
\mathfrak N_L\!\left(B\cap\{\kappa>s\Theta_L\}\right)
\le\frac{4C_{\rm CT}}M+\frac{CM}{s}.
\tag{QH13}
\]
Choose \(M=\sqrt s\) for \(s\ge16\). For smaller \(s\), use \(\mathfrak N_L(B)\le2\) and enlarge the fixed constant. Consequently
\[
\boxed{
\mathfrak N_L\!\left(B\cap\{\kappa>s\Theta_L\}\right)
\le\min\{2,Cs^{-1/2}\}
\quad(s>0).
}
\tag{QH14}
\]
The collision sector in QH3 has mass \(l_L\); retaining it only for a bounded tail event gives
\[
\mathfrak N_L\!\left(\mathsf K\cap\{\kappa>s\Theta_L\}\right)
\le l_L+Cs^{-1/2}.
\tag{QH15}
\]
This does not bound an unbounded count or moment on that collision sector by its mass.

For the original law, the positive query number \(j=k+1\) is known before the parity answer at index \(k\). The score \(\mathbf1_{\{k+1>s\Theta_L\}}\) is therefore predictable. Apply exactly HR5's first-kill cancellation to QH15:
\[
\boxed{
E_{\mu_L}\sum_{k<\tau}\frac{\mathcal L_{1,k}}{V_L}
\mathbf1_{\{k+1>s\Theta_L\}}
\le l_L+Cs^{-1/2}.
}
\tag{QH16}
\]
For \(m_L>0\), divide by \(m_L\) to obtain the tail under the original extinction-weighted selected-query probability
\[
\widehat\mu_{1,L}(d\beta,k)
=\frac{\mathcal L_{1,k}(\beta)}{V_Lm_L}\mu_L(d\beta).
\tag{QH17}
\]
Along any all-real sequence \(L\to\infty\) with \(\delta_L\to0\), one has \(l_L\to0\) and \(m_L\to2\). Hence the selected raw prefix \((k+1)/\Theta_L\) is uniformly tight on that branch. Its displayed limsup tail is at most \((C/2)s^{-1/2}\), with the same model constant convention as QH16.

For the noncollision measure alone, layer cake gives the further uniform fractional moment
\[
\boxed{
\int_B(\kappa/\Theta_L)^q\,d\mathfrak N_L
\le2+\frac{qC}{1/2-q}<\infty,
\qquad 0<q<\tfrac12.
}
\tag{QH18}
\]
The constant two pays the integral from zero to one, using the total mass bound; QH14 pays the remaining integral. No moment at \(q=1/2\), finite mean, or full extinction-measure moment is claimed.

## 4. A separate ordinary-law stopping-time bound

The ordinary original \(\tau\) admits a direct bound under \(\mu_L\), without a small-deficit hypothesis. Use the complete component \(C\) of the **same original sourced-plus-vacuum currents**. Every charged query origin lies in \(C\), and a vertex originates at most six distinct edge queries. Let \(N^{\rm ord}_{M,L}\) count ordinary origins in \(Q_{ML}\) through the completed stop. Then
\[
N^{\rm ord}_{M,L}\le6|C\cap Q_{ML}|,
\qquad
\tau=N^{\rm ord}_{M,L}\quad\text{if }C\subset Q_{ML}.
\tag{QH19}
\]
The ordinary component has exactly the original law \(Q^{\rm aug}_{w_L}\). QH4 and QH10 therefore imply
\[
\mu_L\{\tau>s\Theta_L\}
\le\frac{C_{\rm CT}}M+\frac{CM}{s}.
\]
Optimize as in QH13 to obtain
\[
\boxed{
\mu_L\{\tau>s\Theta_L\}\le\min\{1,Cs^{-1/2}\},
\qquad
E_{\mu_L}(\tau/\Theta_L)^q\le1+\frac{qC}{1/2-q},
\quad 0<q<\tfrac12.
}
\tag{QH20}
\]
This ordinary-law proof does not use \(\mathfrak N_L\), the alternative pairing sector, or HR5. In particular it is valid for all real \(L\ge L_0\) regardless of \(\delta_L\). The repeated-label zero-length trace is retained.

The laws in QH16 and QH20 are different. QH16 controls \(k+1\) in a completed original record biased by the drift at query \(k\); QH20 controls \(\tau\) in the **unweighted** original record. Neither argument estimates \(\tau/\Theta_L\) under \(\widehat\mu_{1,L}\). The original run after its selected query is not the auxiliary run after killing, which has no such continuation. Ordinary tail probabilities cannot be multiplied by an unproved bounded response density to bridge that gap.

## 5. Passage, overlap, and remaining obligation

All calculations above take place in fixed-real-\(L\) critical laws already constructed in SP/KS/HR and CT. CT gives QH4 before any growing-scale study, with the exact original full-Gaussian normalization. The finite window \(Q_{ML}\) makes every local occupation score in HR16/EP3 finite. QH9 provides its explicit uniform bound, after which Markov's inequality and a deterministic choice of \(M\) are legitimate. Fractional moments use Tonelli only for nonnegative functions. No new interchange of an outer-box threshold with \(L\), no false component-size moment, and no uniform integrability assumption for the source response is inserted.

The late published XC manuscript already supplies the exact separated-component marginal, the predictable first-kill pushforward, and spatial charged-origin localization. Those overlapping ingredients are not claimed as new here. HR8 had also explicitly credited the earlier P21 accepted-packing marginal. CT supplies all-real whole-component escape; it is stronger than merely bounding the final origin's position and is what permits QH11 and QH19. HR supplies its explicit coloured transport and local query-count estimate. The additional step here is QH6–QH10's potential/occupation decay and its use to give the raw susceptibility-scale horizon.

Root first proposed combining CT containment with HR local occupation. A crude uniform potential bound would yield a weaker raw-count tail; it is not registered as a separate result. The contributor proposed and checked the CT3 convolution and shell sum, giving the displayed exponent \(1/2\), and then identified the separate direct ordinary-law argument. Root independently checked the two-region convolution, approved the law distinction and ordinary corollary, and required retention of the collision-sector moment boundary. Both are new-lemma authors and neither can supply its independent review.

Fresh reading includes the full HR manuscript, full CT and its complete existing review, full late XC and its existing review, together with the contributor's earlier complete P24 reading of SP, SE, KS, EP and ME. The exact paths, identities and scopes are in the new ledger. CT's primary ADC/MMS proof reading belongs to its recorded reviewer; no primary webpage was newly opened by this contributor. This synthesis does not depend on MNP's unread central proof or the unverified six-vertex computer certificate.

No new finite fixture, numerical diagnostic, old checker, formal proof assistant or author helper was run for QH. The result is an analytic consequence of the stated current laws and bounds. The selected response can still be amplified relative to ordinary probability. No positive retained accessibility, active-pool capacity, or scale-uniform original capture has been obtained; the original non-Gaussian conformal scaling-limit problem remains open.
