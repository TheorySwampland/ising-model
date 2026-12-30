# A current IIC limit with a logarithmically growing number of remote sources

Written 2026-10-07 by the current-mixing investigator, unit Ising 3.3.3. Initial remote main: [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c). This is a quantitative extension of the companion [growing-odd-source-factorization.md](growing-odd-source-factorization.md). Peer units were read only.

The companion closes the source-specific annular deficit for each fixed odd port set. Keeping the source count in the relative multiplicity comparison and in the annular variance gives a uniform theorem when that count itself grows. The leading error is the square root of the source count divided by the number of regular annuli.

## 1. Statement and precise law

Use the critical free nearest-neighbor Ising state on \(\mathbb Z^3\), the original single-current laws \(\mu_A\), and the existing rooted current IIC \(\mu_{u\infty}\). Every local current record retains the complete nonnegative integer count on every edge wholly in \(\Lambda_n\). Total variation is \(\sup_{0\le F\le1}|P(F)-Q(F)|\).

**Theorem.** For every fixed \(0<\delta<1/108\), there exist \(C_\delta,c_\delta>0\) and \(N_\delta<\infty\), independent of the source count, such that, whenever

\[
N\ge N_\delta,\qquad 1\le n\le N^\delta,\qquad
u\in\Lambda_n,\qquad
P\subset\Lambda_N^c,\qquad
k=|P|\ge1\text{ odd},
\tag{LC1}
\]

with \(P\) any finite set of distinct vertices, then

\[
\boxed{
\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\,
\mu_{u\infty}|_{E(\Lambda_n)}
\right)
\le
\min\!\left\{1,\,
C_\delta\left[
\sqrt{\frac{k}{\log N}}+k^2N^{-c_\delta}
\right]\right\}.
}
\tag{LC2}
\]

For any chosen \(p_0\in P\), the same bound also holds with \(\mu_{u\infty}\) replaced by \(\mu_{\{u,p_0\}}\).

Consequently, if \(k_N=o(\log N)\), then the supremum of this local TV over all configurations satisfying LC1 with odd \(k\le k_N\) tends to zero. For \(k_N\le(\log N)^\theta\), \(0\le\theta<1\), the rate is

\[
O_{\delta,\theta}\!\left((\log N)^{-(1-\theta)/2}\right).
\tag{LC3}
\]

No lower bound on a port-port distance, upper bound on the far diameter, or restriction on the port directions is imposed. At each \(N\), the source set is finite before the free-volume limit. The theorem then permits its cardinality to vary with \(N\); it does not postulate an infinite-source current.

The same estimate holds after tensoring both local laws with the same independent vacuum-current marginal, and hence after adding that vacuum locally. This statement does not claim independence from an exterior observation or uniformity after conditioning on a revealed boundary sector.

## 2. Inputs with constants independent of the source count

Write \(G_{xy}=\langle\sigma_x\sigma_y\rangle\), \(g_A=\langle\sigma_A\rangle\), and

\[
f_x=g_{\{x\}\cup P},\qquad
S_x=\sum_{p\in P}G_{xp}g_{P\setminus\{p\}},\qquad
\Omega_x=S_x/f_x\in[1,k].
\tag{LC4}
\]

The exact mixture, common wired exterior statistic and inverse-tilt identity are the finite algebra of [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md), reconstructed in companion GO16–GO22. In particular, under
\(\nu_x=\mathcal L(\mathbf n_0+\mathbf n_{\{x\}\cup P})\), let \(K_x\) count ports in the root component. Let \(M_W^x\) count ports in the other source-bearing components meeting \(W\). The common exterior count is \(\widehat K_W=K_x+M_W^x\).

The earlier peer [complete-odd-annular-bound.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-odd-annular-bound.md), OA3–OA9, already identified the useful relative multiplicity estimate. Its calculation, rather than only its conclusion, is reproduced in Section 3.

The other inputs are:

1. For fixed \(0<\kappa<1/3\), the actual two-point transport and bridge estimates in [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md), and the root-excluded first-entry estimate in [source-multiplicity-response.md](source-multiplicity-response.md), give

\[
\begin{aligned}
\left|\log\frac{G_{vp}}{G_{up}}\right|
&\le C_\kappa M N^{-\kappa}
&& (u,v\in\Lambda_M,\ p\notin\Lambda_N),\\
e_x:=E_{\nu_x}\frac{M_{\Lambda_s}^x}{\widehat K_{\Lambda_s}}
&\le C_\kappa\binom{k}{2}s^2(N-s)^{-\kappa}
&& (x\in\Lambda_M,\ 2M\le s\le N/2).
\end{aligned}
\tag{LC5}
\]

Their constants are independent of \(k\). Each term in the second inequality retains its source coefficient before GKS bounds that coefficient by one; summing over port pairs is the displayed binomial factor.

2. The companion's rooted reflection and quadratic comparison prove

\[
\mathfrak m_M(s):=
\sup_{\substack{x,x'\in\Lambda_M\\p\notin\Lambda_s}}
\operatorname{TV}\!\left(
\mu_{xp}|_{\mathbb E\setminus E(\Lambda_s)},\,
\mu_{x'p}|_{\mathbb E\setminus E(\Lambda_s)}
\right)
\le \frac{C_\nu}{\log s}
\quad(M\le s^\nu,\quad\nu<1/6).
\tag{LC6}
\]

This is GO9–GO15, using the actual single source-component escape \(CH^2/S\), the retained quadratic factor \(g_*(H)^{-1}\), and regular-annulus abundance for every \(\gamma>3/2\). This pair-source input has no dependence on \(P\) or \(k\).

3. The exact local annular comparison from [odd-source-annular-deficit.md](odd-source-annular-deficit.md), (6)–(10), (23), (45), and (48), retains the original source normalizers. Peer [review-concurrent-odd-source-deficit.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-concurrent-odd-source-deficit.md), AD1 and AD26–AD32, gives its explicit cardinality refinement. Section 4 reconstructs the terms needed here; no unspecified \(C_k\) is used.

4. [regular-annuli-susceptibility-upgrade.md](regular-annuli-susceptibility-upgrade.md) provides the regular annuli used below and the actual pair-IIC bound

\[
\eta_1(n,N)\le C_{\delta_0}(\log N)^{-1/2}
\quad(n\le N^{\delta_0},\quad\delta_0<1/9).
\tag{LC7}
\]

All critical spin coefficients and regularity statements belong to the same prescribed infinite-volume state. The finite switches use each finite graph's own source partitions; infinite coefficients are inserted only after their limits.

## 3. Relative multiplicities bound the annular deficit at cost \(k\)

For \(W=\Lambda_s\), define

\[
\alpha_{x,p}=\frac{G_{xp}g_{P\setminus\{p\}}}{S_x},
\qquad
\lambda_x=\sum_{p\in P}\alpha_{x,p}
\mathcal L(\mathbf n_{xp}+\mathbf n_{P\setminus\{p\}}).
\]

The two currents in each branch are independent and retain their full counts. Finite switching proves

\[
\lambda_x=\frac{K_x}{\Omega_x}\nu_x,\qquad
\lambda_x(h_W)=\frac{1-e_x}{\Omega_x},
\qquad h_W=\widehat K_W^{-1}\in[1/k,1].
\tag{LC8}
\]

Every boundary-crossing edge is part of the exterior record defining \(h_W\). On null records define \(h_W\) arbitrarily inside this same interval.

Put

\[
D_W=\operatorname{TV}(\alpha_u,\alpha_v)
+\sum_{p\in P}\alpha_{u,p}
\operatorname{TV}\!\left(
\mu_{up}|_{\mathbb E\setminus E(W)},\,
\mu_{vp}|_{\mathbb E\setminus E(W)}
\right).
\tag{LC9}
\]

Adding the unchanged independent spectator current is a common Markov kernel in each branch, so \(\operatorname{TV}(\lambda_u^{\rm ext},\lambda_v^{\rm ext})\le D_W\).

Let \(R=\Omega_v/\Omega_u\). Subtracting the two equalities in LC8 yields the exact identity

\[
R-1
=\Omega_v[\lambda_u(h_W)-\lambda_v(h_W)]
+R e_u-e_v.
\tag{LC10}
\]

The oscillation of \(h_W\) is at most \(1-1/k\); also \(\Omega_v,R\le k\). Discarding only the favorable term \(-e_v\) gives

\[
R-1\le(k-1)D_W+k e_u.
\tag{LC11}
\]

Suppose \(\eta=\max_p|G_{vp}/G_{up}-1|<1\). Then

\[
1-\eta\le S_v/S_u\le1+\eta,\qquad
\operatorname{TV}(\alpha_u,\alpha_v)
\le\frac{\eta}{1-\eta}.
\]

Since \(f_u/f_v=R/(S_v/S_u)\), LC11 proves

\[
\boxed{
\left(\frac{f_u}{f_v}-1\right)_+
\le
\frac{\eta+(k-1)D_W+k e_u}{1-\eta}.
}
\tag{LC12}
\]

This is a one-sided bound on the relative multiplicity. Bounding \(|\Omega_u-\Omega_v|\) first would introduce an unnecessary second source factor in the logarithmic term.

Let

\[
\eta_N=C_\kappa MN^{-\kappa}
\]

with \(C_\kappa\) enlarged so that LC5 implies both directional pair-ratio errors are at most \(\eta_N\). Take \(N\ge C_0M\) and \(\eta_N\le1/4\), conditions independent of \(k\). Apply LC12 in both root directions and use LC5–LC6. With a constant independent of \(k\), define

\[
\boxed{
B_k=C_\kappa\left[
k\{\mathfrak m_M(s)+\eta_N\}
+k\binom{k}{2}s^2(N-s)^{-\kappa}
\right].
}
\tag{LC13}
\]

For every \(u,v\in\Lambda_M\),

\[
\frac1{1+B_k}\le\frac{f_v}{f_u}\le1+B_k.
\tag{LC14}
\]

No smallness assumption on \(B_k\) was made. This is useful for a theorem with an \(N\)-threshold independent of \(k\).

Now select regular annuli
\(\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j}\), with
\(r\le R_1<\cdots<R_L\le M/2\), fixed sufficiently large separation, and \(r\ge6n\). Define

\[
a_z=\frac{G_{uz}f_z}{f_u},\quad
A_j=\sum_{z\in\mathcal A_j}a_z,\quad
V_j=\sum_{z\in\mathcal A_j}G_{uz},\quad
d_j=\frac{V_j}{A_j},\quad
\mathcal D_P=\frac2{L^2}\sum_{j<L}(L-j)(d_j-1)_+.
\tag{LC15}
\]

By LC14, \(A_j/V_j\ge1/(1+B_k)\), so \(d_j\le1+B_k\). The weights in LC15 sum to \((L-1)/L\le1\), including the empty case \(L=1\). Therefore

\[
\boxed{\mathcal D_P\le B_k.}
\tag{LC16}
\]

The reciprocal is taken only after the positive annular average has been bounded from below. A first moment of source ratios was not substituted for a first moment of their inverse.

For later use, let \(\ell_j(z)=G_{uz}/V_j\) and

\[
w_z^P=\frac{G_{uz}f_z}{L\sum_{v\in\mathcal A_j}G_{uv}f_v},
\qquad
w_z^*=\frac{\ell_j(z)}L.
\]

When \(B_k\le1\), LC14 implies that the normalized tilt of \(\ell_j\) has TV from \(\ell_j\) at most \(CB_k\): its density relative to \(\ell_j\) lies between \((1+B_k)^{-2}\) and \((1+B_k)^2\). When \(B_k>1\), use TV at most one. Thus, for all \(B_k\ge0\),

\[
\operatorname{TV}(w^P,w^*)\le
C\min\{1,B_k\}\le C\sqrt{B_k}.
\tag{LC17}
\]

This last form keeps the final bound valid without a source-dependent smallness threshold.

## 4. The complete source-count budget in the annular local comparison

Fix all sources and scales before finite free exhaustion. On the original product \(Q_A^\Gamma=\mu_{\{u\}\cup P}^\Gamma\otimes\mu_0^\Gamma\), set

\[
U^\Gamma=\frac1L\sum_{j=1}^L
\frac1{A_j^\Gamma}\sum_{z\in\mathcal A_j}
\mathbf1_{\{u\leftrightarrow z\}}.
\tag{LC18}
\]

The finite one-hit identity uses that box's own
\(a_z^\Gamma=G_{uz}^\Gamma f_z^\Gamma/f_u^\Gamma\), and gives
\(E U^\Gamma=1\).

The source-exact exterior strand switch supplies the common local submeasure with equal missing mass \(\rho^\Gamma\). Its first-color consequence is

\[
\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}^\Gamma|_{E(\Lambda_n)},\,
\sum_z w_z^{P,\Gamma}\mu_{uz}^\Gamma|_{E(\Lambda_n)}
\right)
\le\frac12\sqrt{\operatorname{Var}U^\Gamma}+\rho^\Gamma.
\tag{LC19}
\]

The switch preserves both inner integer-count arrays. On a target branch it suffices that the source-bearing components of its second \(zP\)-current avoid the window. Vacuum components of that second current are not required to avoid it. First entry and the two-source bridge bounds consequently give

\[
\limsup_\Gamma\rho^\Gamma
\le C_\kappa\left[
k\frac{n^2}{r}+\binom{k}{2}n^2N^{-\kappa}\right].
\tag{LC20}
\]

The \(k\) in the first term is the exact bound
\(\sum_{p\in P}G_{zp}g_{P\setminus\{p\}}/f_z=\Omega_z\le k\);
the second term sums port-port pairs after retaining and then bounding each GKS source coefficient.

Here is the independent source accounting for the second moment. The coarse bounds

\[
\frac c k\le\frac{f_z}{f_u}\le Ck,\qquad
\frac c kV_j\le A_j\le CkV_j,\qquad
d_j\le Ck
\tag{LC21}
\]

follow from \(S_z/S_u=e^{O(\eta_N)}\) and \(1\le\Omega_z,\Omega_u\le k\). Their constants are independent of \(k\). They remain valid even if \(B_k\) is large.

The finite corrected two-hit majorant, with all its source partitions, is

\[
\begin{aligned}
Q_A(I_zI_v)&\le B(z,v)
+\min\{a_z\mathscr E_z(v),a_v\mathscr E_v(z)\},\\
B(z,v)&=
\frac{G_{uz}G_{zv}f_v+G_{uv}G_{zv}f_z}{f_u},\\
\mathscr E_v(z)&\le C_\kappa\binom{k}{2}N^{-\kappa}.
\end{aligned}
\tag{LC22}
\]

The last expression bounds the original total component that meets ports while avoiding its distinguished marker. It is zero when \(z=v\). The own-unit complete finite proof keeps the internal source partition of each deleted component and proves LC22 before taking spin-coefficient limits.

Let \(g_j=G(0,R_je_1)\). For \(j<\ell\), the first normalized main term in LC22 has weighted average \(d_j+O(kR_j/R_\ell)\), and the second is at most \(Ck g_\ell/g_j\). This uses one source ratio in each term. The same-annulus main sum can be kept symmetric:

\[
\begin{aligned}
\sum_{z,v\in\mathcal A_j}B(z,v)
&=2\sum_{v\in\mathcal A_j}a_v
\sum_{z\in\mathcal A_j}\frac{G_{uz}}{G_{uv}}G_{zv}\\
&\le C A_j\chi_{4R_j}
\le C A_jR_j^3g_j.
\end{aligned}
\tag{LC23}
\]

After division by \(A_j^2\), this costs \(Ck\). Repeated markers are included: \(B(z,z)=2a_z\) bounds the exact one-hit value \(a_z\), and no root-excluded bound is used at its excluded root.

For the correction choose \(a_v\mathscr E_v(z)\), where \(z\) is on the inner annulus. Its normalized sum is bounded by

\[
C_\kappa\binom{k}{2}N^{-\kappa}
\frac{|\mathcal A_j|}{A_j}
\le C_\kappa k\binom{k}{2}\frac{N^{-\kappa}}{g_j}.
\tag{LC24}
\]

The same bound covers \(j=\ell\).

Regularity and the native all-ratio susceptibility sliding estimate give

\[
g_j\ge c\frac{\chi_{R_j}}{R_j^3},\qquad
\frac{\chi_M}{M^2}\le C\frac{\chi_{R_j}}{R_j^2},
\qquad
\frac1{g_j}\le C\frac{M^2R_j}{\chi_M}.
\]

Fixed separation therefore implies

\[
\sum_j[1+(L-j)]\,g_j^{-1}
\le C\frac{M^3}{\chi_M}.
\tag{LC25}
\]

The same constant in the all-ratio sliding bound is applied once at each radius; there is no iteration of its constant across scales.

The separated errors in \(R_j/R_\ell\) and \(g_\ell/g_j\) sum to \(CkL\). The main off-diagonal ones sum to \(L(L-1)\), and subtracting the exact squared mean leaves the signed deficit. Combining LC21–LC25 in the finite spin-coefficient majorant and then taking its limit proves

\[
\boxed{
\limsup_\Gamma\operatorname{Var}U^\Gamma
\le\mathcal D_P+\frac{Ck}{L}
+C_\kappa k\binom{k}{2}
\frac{M^3N^{-\kappa}}{\chi_M L^2}.
}
\tag{LC26}
\]

This is the explicit peer AD1 refinement, now combined with LC16. Its constants depend only on the model, the fixed regularity/separation constants and \(\kappa\). At \(k=1\), the port-port correction vanishes exactly.

All finite local full-count laws in LC19 converge in TV: their parity distributions live on a fixed finite set, and the conditional count kernel on an edge of parity \(\eta\) is
\((J^m/m!)/s_\eta(J)\), restricted to \(m\bmod2=\eta\), with \(s_0=\cosh\), \(s_1=\sinh\). This source-independent kernel turns finite parity convergence into complete-count TV convergence. The finitely many normalized marker weights also converge. Thus LC19–LC26 give the actual infinite-current local bound for each finite \(k\), with the displayed constants independent of \(k\).

## 5. Common-mixture comparison and the uniform error

Let

\[
\Lambda_P=\sum_z w_z^P\mu_{uz}|_{E(\Lambda_n)},\qquad
\Lambda_*=\sum_z w_z^*\mu_{uz}|_{E(\Lambda_n)}.
\]

For a selected original far port \(p_0\), let \(\Lambda_{p_0}\) use the same annuli and component laws but weights proportional on each annulus to \(G_{uz}G_{zp_0}\). The two-point transport gives

\[
\operatorname{TV}(\Lambda_P,\Lambda_*)\le C\sqrt{B_k},
\qquad
\operatorname{TV}(\Lambda_{p_0},\Lambda_*)\le C\eta_N.
\tag{LC27}
\]

For the singleton set, the annular deficit is at most \(C\eta_N\), and LC26 has \(k=1\) and zero port-port correction. Applying LC19 to that pair law, and applying LC19–LC26 to \(P\), gives by the triangle inequality

\[
\boxed{
\begin{aligned}
&\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\,
\mu_{up_0}|_{E(\Lambda_n)}
\right)\\
&\quad\le C_\kappa\left[
\sqrt{B_k}+\sqrt{\frac{k}{L}}
+\frac{\sqrt{k\binom{k}{2}}}{L}
\sqrt{\frac{M^3N^{-\kappa}}{\chi_M}}
+k\frac{n^2}{r}
+\binom{k}{2}n^2N^{-\kappa}
+\sqrt{\eta_N}\right].
\end{aligned}
}
\tag{LC28}
\]

Linear weight errors are bounded by their square-root errors; LC17 permits this even when \(B_k\) is not small. The constants are independent of \(k\).

The comparison uses the common annular mixture only as an intermediate probability law. It does not need a pair-IIC estimate at the marker radius \(r\). To compare with \(\mu_{u\infty}\), add only \(\eta_1(n,N)\) at the original remote-port radius \(N\).

## 6. A source-independent choice of scales

Fix \(\delta<1/108\). Exactly as in companion GO38, choose fixed parameters

\[
\begin{gathered}
0<\kappa<1/3,\qquad 0<\nu<1/6,\qquad \gamma>3/2,\\
2\delta<\alpha,\qquad
\gamma\alpha<a<\nu b,\qquad b<\kappa/2 .
\end{gathered}
\tag{LC29}
\]

Their existence follows from \(3\delta<1/36\). Set

\[
r=\lceil N^\alpha\rceil,\qquad
M=\lfloor N^a\rfloor,\qquad
s=\lfloor N^b\rfloor.
\tag{LC30}
\]

Every scale and every annulus is chosen independently of \(k\) and \(P\). For \(N\) above a threshold depending only on these exponents, all geometric hypotheses hold and the regular-annulus theorem gives \(L\ge c_\delta\log N\). The exterior modulus LC6 applies because \(a<\nu b\).

Consequently

\[
B_k\le C_\delta\left[
\frac{k}{\log N}
+kN^{a-\kappa}
+k^3N^{2b-\kappa}\right],
\qquad
\eta_N\le C_\delta N^{a-\kappa}.
\tag{LC31}
\]

The retained susceptibility satisfies the actual lower bound \(\chi_M\ge cM^{4/3}\). Therefore the third term in LC28 is at most

\[
C_\delta k^{3/2}
\frac{N^{(5a/3-\kappa)/2}}{\log N}.
\tag{LC32}
\]

Every exponent below is positive:

\[
\frac{\kappa-a}{2},\qquad
\frac{\kappa-2b}{2},\qquad
\frac{\kappa-5a/3}{2},\qquad
\alpha-2\delta,\qquad
\kappa-2\delta.
\tag{LC33}
\]

For the third, LC29 gives \(a<\nu\kappa/2<\kappa/12\). For the last, \(2\delta<\alpha<a<\kappa\).

Choose \(c_\delta>0\) no larger than half the minimum of LC33. Square-root subadditivity in LC31, LC32, and \(k^{1/2},k,k^{3/2}\le k^2\) for \(k\ge1\) then imply

\[
\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\,
\mu_{up_0}|_{E(\Lambda_n)}
\right)
\le C_\delta\left[
\sqrt{\frac{k}{\log N}}+k^2N^{-c_\delta}
\right].
\tag{LC34}
\]

The same bound holds after adding LC7, since \(k\ge1\), and \(\delta<1/108<1/9\). TV is always at most one, proving LC2. If \(k_N=o(\log N)\), both terms on the right vanish uniformly for \(k\le k_N\), proving the first consequence. The polynomial remainder for \(k_N\le(\log N)^\theta\) is smaller than LC3, proving the stated rate.

The fixed-\(k\) infinite-source passage in LC8 is justified by almost surely finite fixed-source total components, finite closed-component records, and then truncation, exactly as in companion Section 4. No convergence rate in volume is used. After the passage, all constants in LC5–LC34 have already been bounded independently of \(k\). This order of limits is sufficient for the supremum in LC2; no assertion of volume convergence uniform in \(k\) is needed.

## 7. Source attribution, verification and remaining scope

The relative multiplicity cost in LC11–LC12 was proved previously by peer 3.3.2 for complete odd occurrence lists. The explicit annular variance LC26 was also proved there, from the earlier own-unit finite two-hit correction. The new consequence here is their combination with the actual growing-root exterior modulus from the companion and the common-mixture comparison, yielding the source-count-uniform local theorem LC2.

At the initial remote-main checkpoint, the additional immutable source objects are:

| Read-only source | Git blob | Complete adopted calculation |
|---|---|---|
| Peer 3.3.2 complete-odd-annular-bound.md | e914ebde3788557dea94110e54ba1e09b63390a3 | OA1–OA19, relative multiplicity, first entry, original annular reciprocal |
| Peer 3.3.2 review-concurrent-odd-source-deficit.md | 20260d5334b83c438235f3477fc87ceefb206cfc | Sections 2–4, full finite common measure, corrected two-hit inequality, AD1 and AD26–AD32 |
| Peer 3.3.2 review-concurrent-odd-source-consequence.md | c2ee9d668f7baf4753649a3e3be411f09c42fa99 | Complete manuscript, including the independent reconstruction of every source factor in AD1 |
| Own odd-source-annular-deficit.md | 562a9d97f36b97b6d8753088c266562f00927f38 | Complete finite switching, deleted-component correction and all critical/local estimates through Section 10 |

The other own and peer prerequisites, their exact blobs and primary sources, are listed in companion Section 8. The source documents were read as proofs; the word “review” in a filename was not used as a substitute for checking its calculation. This continuation checked every possible source-dependent constant in LC11–LC34. No numerical current truncation, finite simulation or automated proof claim is involved.

Repeated entries in a finite odd insertion list may be reduced by symmetric difference before defining the source current. Its surviving set has odd positive cardinality at most the list length, so LC2 also applies with the list length in place of \(k\). No positivity assumption is placed on any pairing of its distinct positions beyond the ferromagnetic correlations already used.

This theorem concerns deterministic remote source configurations and full local current counts. It provides neither joint independence from the original exterior total nor a mixing theorem uniform over source-weighted deleted domains or revealed boundary sectors. The original fixed pure-power normalization, full non-Gaussian spin-field limit and Möbius covariance remain unresolved.

The fixed-\(k\) manuscript was kept unchanged while this supplement was prepared. A separate final-file mathematical review is required before adoption.
