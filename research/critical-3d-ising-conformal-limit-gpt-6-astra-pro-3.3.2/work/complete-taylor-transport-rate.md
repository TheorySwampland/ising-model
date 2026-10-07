# Complete positive-Taylor transport at an explicit logarithmic rate

Research batch 20, 2026-10-07. Unit: Ising 3.3.2. This note independently checks the new cardinality input from the equal-status Ising 3.3.3 unit and derives its consequence for the original Gaussian source. Section 1 records the fixed source identities and actual reading boundary. The source-count sum, normalization and passage arguments are analytic; no numerical spin or current computation is used.

**Result.** The new finite-source bounds upgrade CT7 from qualitative transport to an explicit \(O_{A,Z,\zeta}(1/\log N)\) bound for the complete original positive Taylor law. The root window enlarges from \(0<\zeta<1/54\) to every \(0<\zeta<1/45\). This follows by summing polynomial source-cardinality errors directly, with no source-order cutoff. It does not close the original Gaussian radial forcing or HI43.

## 1. Fixed input, reading boundary, and the cardinality check

The input is fixed at commit `36721ad31a54f84965e18069de05c8c2c9e664d6`. All four paths below are within `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/`. Fetched bytes were verified against the listed Git blobs before reading.

| Path | Git blob | Bytes | SHA-256 |
|---|---|---:|---|
| `work/logarithmic-source-cardinality.md` | `b964a223878dfb7cbfdf886f0ae898a0207956e2` | 21694 | `0cc7f3cdce262a58720841167bcea44e30c758acef851c5a31c582ae5e693156` |
| `work/regular-guard-source-windows.md` | `0a78185182e39d8e0bbeea1e4ed5b1bf2ae7a799` | 14054 | `cbf86ddf39ea82fb712b82425e3a077eed353f30e9d568caac8e47e9a0a69ba9` |
| `work/review-logarithmic-source-cardinality.md` | `2899cb244ad849fb8f9b360c732cece419cb7719` | 22839 | `28faaffdfb1c4d9e3102a37604895d4f35a4db8fea0dfa0c4d968adcc35c754c` |
| `work/review-regular-guard-source-windows.md` | `62d2f092637604570045670f553ce24e27678a08` | 21642 | `e132a7f456493370f54544ee8775a5f150edb1deafa6237627a33767de84c064` |

Both complete main proofs were read. The accompanying reviews were used to locate and recheck the finite-source threshold, reverse-root weights, marker-sector geometry and free-state passages; their verdicts are not premises. The earlier complete quadratic and regular-annulus inputs were read during the CT audit. This is not a claim of a fresh full audit of every ancestral manuscript.

The own-unit starting point is `work/complete-taylor-source-transport.md`, CT1–CT7, SHA-256 `f1818c78a314597cbb386aaf2f06f9abd41511dfdce6a3bc3db15e7bbbad737f`, Git blob `8f52c29be9ef00bdf634bb3d78fb57a28c0dfa95`. Its independent review, `review-complete-taylor-source-transport.md`, and the source definitions in `positive-tilt-source-multiplicity.md`, PT1–PT11 and Section 7, remain dependencies. The all-order source moments and near-occurrence bounds below are retained earlier results, not new discoveries in this batch.

### 1.1 Why the new finite-source constants are usable

For an arbitrary finite odd set of distinct remote ports \(P\), let \(k=|P|\),

\[
g_{xP}=\langle\sigma_x\sigma_P\rangle_0,
\qquad \nu_x=\mathcal L(n_0+n_{\{x\}\cup P}),
\qquad 1\le K_x,\Omega_x=E_{\nu_x}K_x\le k.
\]

The exact pair-plus-unchanged-spectator mixture has density \(K_x/\Omega_x\) relative to \(\nu_x\). Wiring a common window \(W\) gives the common inverse factor \(h_W=1/\widehat K_W\in[1/k,1]\), with \(\widehat K_W=K_x+M_W^x\). Writing \(e_x=E_{\nu_x}(M_W^x/\widehat K_W)\), LC8–LC10 give

\[
\lambda_x(h_W)=\frac{1-e_x}{\Omega_x},\qquad
R-1=\Omega_v[\lambda_u(h_W)-\lambda_v(h_W)]+Re_u-e_v,
\quad R=\frac{\Omega_v}{\Omega_u}.
\tag{TR1}
\]

Since \(\operatorname{osc}h_W\le1-1/k\), \(R,\Omega_v\le k\), the positive part is bounded by \((k-1)D_W+ke_u\). The reverse-root comparison uses its own pair weights; it has the same uniform estimate and introduces no additional power of \(k\). Applying the two directions bounds both reciprocal ratios without requiring their eventual error bound to be less than one. The corresponding spin-ratio calculation retains its factor \(1/(1-\eta)\); only the two-point error \(\eta<1/4\), with a threshold independent of \(k\), is needed.

Thus the new relative estimate avoids an unnecessary additional factor of \(k\). The marked exterior comparison has the different exact cost

\[
\operatorname{TV}_{\rm marked}\le 2(\beta_u+\beta_v)+kD_W,
\tag{TR2}
\]

where \(\beta_x\) is the nonroot sourced-component hit probability. In particular, the hit error is not multiplied by a further \(k\) in TR2. The relative spin bound will have a \(k^3\) power remainder, whereas the marked-law bound has \(k^2\).

The LC local-current proof was also checked for its original source normalizers. Its same-annulus term has a symmetrized \(Ck/L\) cost, rather than \(Ck^2/L\); the nonroot two-hit correction retains the original partition and the factor \(k\binom{k}{2}\). The common local mixture is compared to the chosen original pair before the single pair-to-IIC passage at the original outer scale. Local full counts pass through the common parity-conditioned Poisson kernel. These facts support the stated source-independent thresholds; no finite-volume normalizer is silently replaced by its infinite-volume value.

### 1.2 What the guard changes

The quadratic pair comparison has the form

\[
\mathfrak m_h(S)\le C\left[\frac h m+\frac1L+
             \frac{\rho_H(S)}{g_*(H)}\right].
\tag{TR3}
\]

The rooted single-current reflection estimate gives \(\rho_H(S)/g_*(H)\le C/[Sg_*(H)^2]\). The two short-source denominators are both retained. At a regular radius \(R_*\), the actual susceptibility lower bound and P1/P3 annular properties give \(G(R_*e_1)\ge cR_*^{-5/3}\). Choosing \(H=R_*/8\), MMS therefore gives the all-pairs short-source lower bound \(g_*(H)\ge cH^{-5/3}\). This improved lower bound is asserted only at the selected guard-compatible \(H\).

Choose \(\nu<d\), \(\gamma_e>3/2\), and \(\gamma_e d<e<3/10\). Select a separated family of regular radii between \(m=S^d\) and \(U=S^e\); use its final radius as \(R_*\) and retain the other radii in the original quadratic comparison. The number retained remains \(L\asymp\log S\), all their original admissible marker sectors remain inside the guard, and

\[
\mathfrak m_h(S)\le C\left[S^{\nu-d}+\frac1{\log S}
                                  +S^{10e/3-1}\right]
\le\frac{C_\nu}{\log S},\qquad h\le S^\nu,
\quad 0<\nu<1/5.
\tag{TR4}
\]

The guard is selected separately for every sufficiently large outer \(S\). This is an all-scale assertion, not a restriction to a regular subsequence. No new abundance statement at the smaller guard radius is presumed.

### 1.3 Precisely the finite-source theorem to be summed

For every fixed \(0<a<1/30\), GS13–GS14 provide \(b,c_a>0\) and constants \(C_a,R_a\), independent of every finite odd \(k\), such that for all \(R\ge R_a\), all \(u,v\in\Lambda_{R^a}\), and all distinct \(P\subset\Lambda_R^c\),

\[
\left|\frac{g_{vP}}{g_{uP}}-1\right|
\le C_a\left[\frac{k}{\log R}+k^3R^{-c_a}\right],
\tag{TR5}
\]

and, with \(s=R^b\),

\[
\operatorname{TV}\left(
 \mathcal L_{\nu_u}(N_{\rm tot}|_{\mathcal E_{\Lambda_s}},\mathcal R_u),
 \mathcal L_{\nu_v}(N_{\rm tot}|_{\mathcal E_{\Lambda_s}},\mathcal R_v)
\right)
\le \min\left\{1,C_a\left[\frac{k}{\log R}+k^2R^{-c_a}\right]\right\}.
\tag{TR6}
\]

The original root-marked complete port partition is included, and the exterior edge set includes boundary-crossing edges. There is no port-separation, direction or diameter restriction. One may choose

\[
0<\kappa<1/3,\quad 0<\nu<1/5,\quad a<\nu b,
\quad b<\kappa/2,\qquad
0<c_a\le\min(\kappa-a,\kappa-2b).
\tag{TR7}
\]

The two assertions are not merely estimates along a chosen \(k_R=o(\log R)\). They hold for every finite \(k\) with the same threshold and with the displayed polynomial errors, even when those errors are large. This is the fact needed for the unrestricted sum below.

## 2. The original Gaussian source and its full occurrence moments

Work in the actual critical, zero-field nearest-neighbor Ising free state. Put

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\langle w_N,Gw_N\rangle,\qquad
f_N=V_N^{-1/2}w_N,\qquad X_N=f_N\cdot\sigma,
\quad E_0X_N^2=1.
\tag{TR8}
\]

For \(0<z\le Z\), let \(H_u(z)=E_0[\sigma_u\sinh(zX_N)]\). The original ordered odd-list distribution is

\[
Q_u(m,\mathbf p)=\frac{z^m}{m!H_u(z)}
 \left(\prod_{j=1}^mf_N(p_j)\right)
 g_{\{u\}\triangle\{p_1\}\triangle\cdots\triangle\{p_m\}},
\quad m\ge1\text{ odd}.
\tag{TR9}
\]

Conditional on the list, draw the actual sourced current and an independent vacuum current. Keep the ordered occurrence labels, including repeated labels and labels coinciding with the root. The full joint law will also be denoted \(Q_u\) when its meaning is unambiguous.

PT10 and \(H_u(z)\ge z(Gf_N)_u\) yield, for \(m=2\ell+1\),

\[
Q_u(m=2\ell+1)
\le\frac{(z^2/2)^\ell}{\ell!}.
\]

Consequently every fixed nonnegative integer moment is uniformly bounded:

\[
E_{Q_u}m^j\le M_j(Z):=
\sum_{\ell\ge0}(2\ell+1)^j\frac{(Z^2/2)^\ell}{\ell!}<\infty.
\tag{TR10}
\]

The majorant need not sum to one. For example, with \(q=Z^2/2\),

\[
M_1=e^q(1+2q),\quad M_2=e^q(1+8q+4q^2),\quad
M_3=e^q(1+26q+36q^2+8q^3).
\]

The bound is uniform in \(N,u\) and all \(0<z\le Z\); its validity does not depend on a positive lower bound on \(z\). These are moments of the full original list distribution, before any good-set conditioning.

For the fixed-scale construction, first use each actual finite source set and its established free-state current law, then form the countable positive list mixture. If a finite spatial source truncation or finite-volume approximation is used, retain the same coefficient \(V_N^{-1/2}\) from TR8. Its intermediate variance is at most one, not necessarily one; the same pairing majorant and lower odd normalizer still apply. Increasing the spatial source cutoff with this fixed coefficient recovers TR9. There is no new infinite-source current and no claimed identity with a ghost-current measure.

## 3. A common geometric good event with no cardinality cutoff

Fix \(A,Z<\infty\) and

\[
0<\zeta<1/45.
\]

Choose \(0<r<2/3\) and \(0<a<1/30\) such that \(\zeta<ra\), and take \(b,c_a\) as in TR7. For an integer center \(x_0\) with \(|x_0|\le AN\), set

\[
R=N^r,\qquad h=N^\zeta,\qquad s=R^b,\qquad
u,v\in x_0+\Lambda_h.
\tag{TR11}
\]

Integer rounding and fixed multiplicative constants are absorbed using the strict gaps. In particular \(h\ll R\), and both roots are in the inner half of the common exclusion cube \(B=x_0+\Lambda_R\).

Let \(\mathcal G\) be the event that all original occurrences lie outside \(B\), and no two occurrences coincide. **There is no restriction on \(m\).** CT3 gives the exact repeat-pair expectation

\[
E_{Q_u}\sum_{i<j}\mathbf1_{\{p_i=p_j\}}
=\frac{z^2}{2}\sum_xf_N(x)^2\le\frac{C_Z}{\chi_N}.
\tag{TR12}
\]

CT4–CT5, or the earlier TC11–TC13 calculation, give

\[
Q_u(\exists j:p_j\in B)
\le C_{A,Z}\left[\frac{R^2}{\chi_N}+\frac{R^3}{N^3}\right].
\tag{TR13}
\]

The near-root estimate uses the one-distinguished-root Wick sum, \((Gf_N)_u\ge c_AV_N^{-1/2}\chi_N\), \(\sup_x(Gf_N)_x\le CV_N^{-1/2}\chi_N\), and \(V_N\asymp N^3\chi_N\). Its volume term is \(R^3/N^3\), with no extra susceptibility denominator. No independent-label sampling is assumed.

Thus, at either root,

\[
Q_u(\mathcal G^c),Q_v(\mathcal G^c)
\le C_{A,Z}\mathcal E_N,
\qquad
\mathcal E_N:=N^{2r-4/3}+N^{3r-3}+N^{-4/3}.
\tag{TR14}
\]

Only the actual bounds \(\chi_N\ge cN^{4/3}\) and \(\chi_R\le CR^2\) enter. All three exponents decay when \(r<2/3\). The repeated marks are excluded only on this controlled proof event; the final laws retain their original full indexed partition on its complement.

## 4. Normalize only after summing the full cardinality error

Let \(P_u,P_v\) be the list marginals of \(Q_u,Q_v\), conditioned on the common event \(\mathcal G\). For every list in this event, its distinct port set has \(k=m\), and after translation by \(x_0\), TR5 applies. Set

\[
\rho(m,\mathbf p)=\frac{g_{vP}}{g_{uP}}>0.
\]

Since the remaining coefficient in TR9 is the same at both roots, the exact conditional-good list density is

\[
\frac{dP_v}{dP_u}=\frac{\rho}{\overline\rho},
\qquad \overline\rho=E_{P_u}\rho.
\tag{TR15}
\]

This is the step at which \(H_u,H_v\) cancel. They have not been canceled in either original unconditioned law.

For sufficiently large \(N\), TR14 gives \(Q_u(\mathcal G)\ge1/2\). By TR5 and the full moments TR10,

\[
\begin{aligned}
\delta_u:=E_{P_u}|\rho-1|
&\le C_a\left[\frac{E_{P_u}m}{\log R}
                         +R^{-c_a}E_{P_u}m^3\right]\\
&\le C_{A,Z,a}\left[\frac1{\log R}+R^{-c_a}\right].
\end{aligned}
\tag{TR16}
\]

Every moment under \(P_u\) is bounded by its original \(Q_u\) moment divided by \(Q_u(\mathcal G)\). In particular, no pointwise smallness of the error at a large \(m\) is required. Only after this unrestricted sum do we choose \(N\) so that \(\delta_u\le1/2\). Then \(\overline\rho\ge1-\delta_u\), and

\[
\operatorname{TV}(P_u,P_v)
=\frac12E_{P_u}\left|\frac{\rho}{\overline\rho}-1\right|
\le\frac{\delta_u}{1-\delta_u}
\le2\delta_u.
\tag{TR17}
\]

The lower bound is on the averaged normalizer. It is not an assertion that every source ratio is close to one uniformly over all \(m\).

For the same good list, let \(T_u^{m,\mathbf p},T_v^{m,\mathbf p}\) denote the conditional joint exterior-total/marked-partition laws in TR6. Their common abstract label space uses indices \(1,\ldots,m\) and one abstract root mark. On \(\mathcal G\), this is a bijective relabeling of the peer's distinct-port record. Thus

\[
\begin{aligned}
E_{P_u}\operatorname{TV}(T_u^{m,\mathbf p},T_v^{m,\mathbf p})
&\le C_a\left[\frac{E_{P_u}m}{\log R}
                          +R^{-c_a}E_{P_u}m^2\right]\\
&\le C_{A,Z,a}\left[\frac1{\log R}+R^{-c_a}\right].
\end{aligned}
\tag{TR18}
\]

Countable mixture comparison gives the sum of TR17 and TR18 for the two conditioned full records. Restoring both original bad-list masses costs at most their sum, bounded by TR14.

## 5. Quantitative complete-Taylor theorem

Let \(\mathcal R_u\) be the original complete partition of all ordered occurrence marks and the root mark by total-current connectivity. Repetitions retain separate indices. Define the record

\[
\mathscr O_u=\left(m,\mathbf p,
 N_{\rm tot}|_{\mathcal E_{x_0+\Lambda_s}},\mathcal R_u\right).
\]

The preceding comparison proves

\[
\boxed{
\operatorname{TV}\big(\mathcal L_{Q_u}(\mathscr O_u),
                       \mathcal L_{Q_v}(\mathscr O_v)\big)
\le C_{A,Z,a,r}\left[
\frac1{\log N}+N^{-rc_a}
+N^{2r-4/3}+N^{3r-3}+N^{-4/3}\right].
}
\tag{TR19}
\]

In particular, for each fixed \(0<\zeta<1/45\), there are \(\eta>0\), a permitted buffer exponent and constants independent of \(N,u,v,x_0,z\) such that

\[
\operatorname{TV}\big(\mathcal L_{Q_u}(\mathscr O_u),
                       \mathcal L_{Q_v}(\mathscr O_v)\big)
\le C_{A,Z,\zeta}\left[\frac1{\log N}+N^{-\eta}\right],
\qquad 0<z\le Z.
\tag{TR20}
\]

One may take \(\eta=\min(rc_a,4/3-2r,3-3r,4/3)>0\). Auxiliary exponent choices are fixed once \(\zeta\) is fixed. The theorem compares the full original, unconditioned laws; all order tails, repeats and near-source records remain present. No diagonal selection of a Taylor cutoff is hidden in TR19 or TR20. The sum is justified by the original countable positive probability law and polynomial moment bounds, rather than by an interchange of an unproved uniform infinite-source current limit.

A concrete enlarged-window choice is

\[
r=\frac58,\quad a=\frac{31}{1000},\quad
b=\frac{41}{250},\quad \kappa=\frac{33}{100},\quad
\nu=\frac{39}{200},\quad \zeta=\frac1{52},\quad c_a=\frac1{500}.
\tag{TR21}
\]

Indeed \(\zeta<ra=31/1600\), \(a<\nu b=0.03198\), \(b<\kappa/2=0.165\), and \(c_a\le\min(\kappa-a,\kappa-2b)=0.002\). The exclusion radius is \(N^{5/8}\), the exterior buffer is \(N^{41/400}\), and

\[
\operatorname{TV}\le C_{A,Z}\left[(\log N)^{-1}+N^{-1/800}\right]
\quad\text{for roots in a window of radius }N^{1/52}.
\tag{TR22}
\]

All exponent computations here are exact arithmetic in a proof, not a numerical verification of an Ising assumption. The particular power \(1/800\) is only a convenient feasible remainder; no optimality is claimed.

## 6. The precise response consequence

The original indexed partition records

\[
K_u=\sum_{j=1}^m\mathbf1_{\{p_j\in C_u\}},\qquad
1\le K_u\le m,\qquad
\Omega_{N,u}(z)=E_{Q_u}K_u,
\quad d_{N,z}(u)=1-\Omega_{N,u}(z)^{-1}.
\tag{TR23}
\]

A bare TV-to-unbounded-expectation truncation would lose the leading rate unnecessarily. Instead repeat the good-mixture proof with the common observable \(K\le m\). The conditional-kernel term is bounded by

\[
E_{P_u}\left[m\,\operatorname{TV}(T_u,T_v)\right]
\le C\left[\frac{E_{P_u}m^2}{\log R}
                     +R^{-c_a}E_{P_u}m^3\right].
\]

The weighted list-tilt term is at most

\[
\frac{E_{P_u}[m|\rho-1|]+\delta_uE_{P_u}m}{1-\delta_u}
\le C_{A,Z}\left[(\log R)^{-1}+R^{-c_a}\right],
\tag{TR24}
\]

using moments through \(m^4\). Restoring a bad set costs at most

\[
E_{Q_u}[m;\mathcal G^c]
\le M_2(Z)^{1/2}Q_u(\mathcal G^c)^{1/2},
\]

and the good-law normalization correction is smaller. Therefore

\[
|\Omega_{N,u}(z)-\Omega_{N,v}(z)|
+|d_{N,z}(u)-d_{N,z}(v)|
\le C_{A,Z,a,r}\left[
(\log N)^{-1}+N^{-rc_a}+\mathcal E_N^{1/2}\right].
\tag{TR25}
\]

Here the map \(x\mapsto1-x^{-1}\) is 1-Lipschitz on \([1,\infty)\). The same weighted proof applies to the wired count \(\widehat K_W\le m\), which is a common function of the labels and exterior total counts.

There is also a particular local-score consequence without any new arbitrary joint-law premise. For an adjacent edge \(e=\{u,v\}\subset E(W)\), the exact source-color parity transport PT21–PT23 gives, with \(r_z=H_v(z)/H_u(z)>0\),

\[
\frac{\operatorname{Cov}_{Q_u}(\Psi_e,F)}{r_z}
=E_{Q_v}F-E_{Q_u}F.
\tag{TR26}
\]

For a common \(0\le F\le1\) depending on the preserved ordered labels and exterior total counts, TR19 bounds the right side. For \(F=\widehat K_W\), the weighted proof does so at the leading inverse-logarithmic rate. An arbitrary function of the original full partition need not be preserved by the local edge resampling, so TR26 is not asserted for such a function merely because it occurs in TR19.

These rate consequences do not improve the existing scalar positive-field Gaussian profile estimate \(|\Omega_{N,v}-\Omega_{N,u}|\le C_{A,Z}z^2|u-v|/N\). They quantify a stronger full-record transport statement and its compatible observables.

## 7. What remains missing for the original Gaussian forcing and HI43

For the original variance-normalized Gaussian source, the exact scale derivative is still

\[
\partial_{\log N}L_{f_N}(z)
=-z^2\langle a_N,A_{N,z}1\rangle_{\nu_N},\qquad
a_N(u)=|u|^2/N^2-\tfrac12\partial_{\log N}\log V_N.
\tag{TR27}
\]

TR19 compares roots at one fixed source scale on a window \(N^\zeta\), while this pairing samples a region of diameter \(O(N)\) and its source, covariance weight and response operator all vary with \(N\). A direct chain across that region uses order \(N^{1-\zeta}\) windows. Its available error bound is then \(N^{1-\zeta}/\log N\), which does not vanish. Such a chaining argument would need a local error \(o(N^{\zeta-1})\) merely to prove macroscopic flatness, followed by additional signed or integrable control of the scale primitive. Even a direct forcing bound \(C_Z/\log N\), which TR19 alone does not give, would have divergent integral against \(dN/N\).

The improved cardinality constants therefore remove the former unspecified Taylor cutoff modulus, but supply neither the missing radial cancellation sign nor an integrable logarithmic-scale forcing. They do not show that the actual transport cannot have a faster rate; the present proof establishes only the displayed logarithmic bound.

HI43 has a distinct remaining observation and rate problem. It asks for a uniform \(C/L^2\) signed variation bound on the centered distinct-scale fourth remainder \(\mathscr R_{x,4}^\Gamma\), tested against each finite projection of a retained **first-color** exterior record before the prescribed free-exhaustion upper limit. HI40 retains all signed chain-mass corrections. The gains involve several target components in the same retained-current/vacuum union, their complete vertex sets, and alternating deleted correlations on their unions.

TR19 retains exterior **total** counts and one original marked port partition. It does not specify that retained-color, multi-target joint deletion law. The particular exact RN identity TR26 does not identify the HI43 signed measure. Separate local-color and exterior-total marginals cannot be joined by declaring independence. Even on the matching two-current exterior observation, the finite-source theorem supplies an inverse first logarithm; summing its \(m,m^2,m^3\) factors does not create a second inverse logarithm or control the signed HI40 chain corrections.

The guard improves available root windows and geometric error budgets. Its all-scale choice does not prove the retained-color multi-hole estimate. The finite negative component record already retained in HI30 is compatible with the present positive theorem; it is neither a counterexample to TR19 nor a substitute for its different hypotheses.

Thus the adopted new statement is a quantitative complete-Taylor transport theorem, with the full original normalizer and labeled exterior record. Persistent non-Gaussianity, the required pure-power normalization, unique full-mesh field convergence and the specified full conformal/OS conjunction remain outside its proved scope.
