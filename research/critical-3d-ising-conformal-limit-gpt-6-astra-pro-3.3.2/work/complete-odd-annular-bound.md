# An all-order annular deficit bound with the original odd Taylor normalization

Research date: 2026-10-06 UTC. Independent unit 3.3.2, radial branch, batch 15. This is a new analytical consequence for independent review. The original fixed pure-power, full all-real-mesh, non-Gaussian conformal-field target remains open.

The positive pair mixture controls the actual source-specific annular deficit at every odd Taylor order. Comparing the relative root multiplicities in the required one-sided direction gives a polynomial cost of degree at most three in the number of occurrences. Complete Taylor moments absorb that cost with the original denominator \(H_{N,u}(z)\). Every occurrence is retained, including repeated remote positions, and the far event remains a subprobability. The bound retains the actual pair-current exterior discrepancy. It does not supply a growing-scale rate for that discrepancy or a signed radial cancellation.

## 1. Sources and relation to the existing results

The fixed repository checkpoint is 6a427f00b537682e2eef2cadf3c0a1dd7f38467f. The positive mixture and inverse exterior tilt were fully read in peer 3.3.3, work/odd-source-total-current-mixing.md, blob d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4. The root-excluded first-entry bound was reconstructed from the complete §§1–2 of work/source-multiplicity-response.md, blob ed714c80d02efcaac1d3136261465a64e5869dd6. The actual critical bridge and relative-gradient estimates were read in the complete work/adaptive-spectral-regularity.md, blob 7680484a096691cdb42b0691ca1bca5cd16af385.

The complete native work/review-concurrent-odd-source-deficit.md, AD1–AD42, fixes the source-specific deficit, its original \(H\)-normalized Taylor average, and the all-order factorial moments. Its AD35 is the quantity bounded below. The independent complete audit of the three-port annealed and deleted-domain recursion manuscripts and their full reviews is recorded separately. No deleted-domain mixing theorem is assumed here.

The companion batch15-radial-pair-palm-signed-flow.md proves the occurrence-level switching identity and root-excluded estimate from complete finite sums in RP6–RP10. We restate and check the pieces needed here. The present result concerns the odd law with denominator \(H\). The companion RP12–RP20, with its separate pair Palm probability and denominator \(M\), handles the original selected-surplus law. These are different statements.

## 2. A one-sided relative-multiplicity comparison

Start on a finite connected zero-field ferromagnetic graph, retaining all integer-current weights. Let \(g_A=Z_A/Z_0\), \(G_{xy}=g_{\{x\}\triangle\{y\}}\). Fix an odd ordered occurrence list \(\mathbf p=(p_1,\ldots,p_r)\), with repetitions allowed, and two roots \(u,v\) in a common connected window \(B\) avoiding every occurrence. Write
\[
A(\mathbf p)=\mathop{\triangle}_{i=1}^r\{p_i\},\qquad
F_x=g_{\{x\}\triangle A(\mathbf p)},\qquad
\nu_x=\mathcal L(n_0+n_{\{x\}\triangle A(\mathbf p)}).
\]
Under \(\nu_x\), let \(K_x\) count the occurrences in the original component containing \(x\), let \(M_B^x\) count the occurrences in all other original components meeting \(B\), and put
\[
\widehat K_B=K_x+M_B^x,\qquad
\Omega_x=E_{\nu_x}K_x,\qquad
h_B=\widehat K_B^{-1},\qquad
e_x=E_{\nu_x}\frac{M_B^x}{\widehat K_B}.
\tag{OA1}
\]
The same \(\widehat K_B\) is read from the total exterior after deleting only internal edges of \(B\) and wiring all vertices of \(B\). Crossing edges remain. First entry of every port-to-window path proves this equality. On either source law, \(K_x\) and \(\widehat K_B\) are odd and belong to \([1,r]\). The count \(M_B^x\) is even. Null exterior records can be assigned any value of \(h_B\) in \([1/r,1]\).

Remove a single occurrence index \(i\), and put
\[
h_i=g_{A(\mathbf p\setminus i)},\qquad
S_x=\sum_{i=1}^rG_{xp_i}h_i,\qquad
a_{x,i}=\frac{G_{xp_i}h_i}{S_x},
\]
\[
\gamma_{x,i}=\mathcal L(n_{xp_i}+n_{A(\mathbf p\setminus i)}),
\qquad
\lambda_x=\sum_{i=1}^ra_{x,i}\gamma_{x,i}.
\tag{OA2}
\]
Switching with a bounded function \(T\) of the complete integer total gives
\[
G_{xp_i}h_iE_{\gamma_{x,i}}T
=F_xE_{\nu_x}[T\mathbf1_{\{x\leftrightarrow p_i\}}].
\]
The identity removes that index even if another occurrence has the same position. Summing the identity over all indices proves
\[
S_x=F_x\Omega_x,\qquad
\lambda_x=\frac{K_x}{\Omega_x}\nu_x,\qquad
\lambda_x(h_B)=\frac{1-e_x}{\Omega_x}.
\tag{OA3}
\]
These are identities on the complete total-current space and its exterior. They do not identify the separate original colors.

Define the actual single-current exterior discrepancies
\[
\epsilon_i(B)=\operatorname{TV}\left(
 \mu_{up_i}|_{E\setminus E(B)},\
 \mu_{vp_i}|_{E\setminus E(B)}\right),
\]
\[
\mathfrak d_B=
\operatorname{TV}(a_u,a_v)+\sum_{i=1}^ra_{u,i}\epsilon_i(B).
\tag{OA4}
\]
The TV convention is \(\operatorname{TV}(P,Q)=\sup_A|P(A)-Q(A)|\). For each \(i\), adding the same independent current \(\mu_{A(\mathbf p\setminus i)}\) and retaining its sum with the pair current is a common Markov kernel. Thus
\[
\operatorname{TV}(\lambda_u^{\rm ext},\lambda_v^{\rm ext})
\le\mathfrak d_B.
\tag{OA5}
\]
No mixing hypothesis is placed on the possibly many-source spectator current.

Let \(R=\Omega_v/\Omega_u\). Equation (OA3) gives the exact identity
\[
R-1
=\Omega_v[\lambda_u(h_B)-\lambda_v(h_B)]
 +R e_u-e_v.
\]
The oscillation of \(h_B\) is at most \(1-1/r\), and \(1\le\Omega_u,\Omega_v\le r\). Discarding only the favorable term \(-e_v\) proves
\[
\boxed{R-1\le(r-1)\mathfrak d_B+r e_u.}
\tag{OA6}
\]
Comparing the relative multiplicity directly is useful here: the coefficient of \(\mathfrak d_B\) is \(r-1\), whereas bounding \(|\Omega_u-\Omega_v|\) first and then discarding its denominator costs an extra factor of \(r\).

Suppose
\[
\eta=\max_{1\le i\le r}\left|
 \frac{G_{vp_i}}{G_{up_i}}-1\right|<1.
\]
Writing \(\bar r=S_v/S_u\), one has
\[
1-\eta\le\bar r\le1+\eta,\qquad
a_{v,i}=a_{u,i}\frac{G_{vp_i}/G_{up_i}}{\bar r},
\qquad
\operatorname{TV}(a_u,a_v)\le\frac{\eta}{1-\eta}.
\tag{OA7}
\]
Since \(F_u/F_v=R/\bar r\), (OA6) yields
\[
\boxed{
\left(\frac{F_u}{F_v}-1\right)_+
\le
\frac{\eta+(r-1)\mathfrak d_B+r e_u}{1-\eta}.
}
\tag{OA8}
\]
In particular, for \(\eta\le1/2\),
\[
\left(\frac{F_u}{F_v}-1\right)_+
\le Cr\left[
 \eta+\max_i\epsilon_i(B)+e_u\right].
\tag{OA9}
\]
For \(r=1\), \(e_u=0\), (OA8) contains no exterior mixing cost and reduces to the original pair-ratio bound.

## 3. The nonroot error is polynomial for every occurrence list

For a vertex \(y\) different from the root and every occurrence position, let
\[
M_y=\sum_{i=1}^r
\mathbf1_{\{y\leftrightarrow p_i,\ y\not\leftrightarrow u\}}
\]
under \(\nu_u\). The complete two-switch proof in the companion RP9 gives
\[
F_uE_{\nu_u}M_y
\le
2\sum_{1\le i<j\le r}
G_{yp_i}G_{yp_j}
g_{\{u\}\triangle A(\mathbf p\setminus\{i,j\})}.
\tag{OA10}
\]
Its source restriction is essential. After the first switch from \(y\) to \(p_i\), the source-bearing component at \(y\) avoids \(u\), so it must meet a surviving source represented by another index \(j\). The union bound is over occurrence indices. An independent vacuum is introduced only to upper-bound this single-current connection before the second switch; it is never inserted into the original total. The two possible orders of each removed pair produce the coefficient two. Repeated positions are compatible with the symmetric-difference identities.

Put \(F_{ij}=g_{\{u\}\triangle A(\mathbf p\setminus\{i,j\})}\). GKS gives
\[
G_{p_ip_j}F_{ij}\le F_u.
\tag{OA11}
\]
For \(p_i=p_j\), this states \(F_{ij}=F_u\), since \(G_{p_ip_j}=1\). Thus (OA10), division only by the positive \(F_u\), and first entry imply
\[
e_u\le E_{\nu_u}M_B^u
\le
2\sum_{y\in\partial_{\rm in}B}
\sum_{i<j}\frac{G_{yp_i}G_{yp_j}}{G_{p_ip_j}}.
\tag{OA12}
\]

Now use the actual critical nearest-neighbor free state on \(\mathbb Z^3\). For every fixed \(0<\kappa<1/3\), the audited adaptive bridge estimate is
\[
\frac{G_{ya}G_{yb}}{G_{ab}}
\le C_\kappa
\min\{|y-a|_\infty,|y-b|_\infty\}^{-\kappa}
\quad(a\ne b,\ y\notin\{a,b\}).
\tag{OA13}
\]
For a repeated pair \(a=b\), the left side is \(G_{ya}^2\), which is at most \(C|y-a|_\infty^{-2}\) by the critical infrared bound and hence also satisfies the required weaker estimate. Therefore (OA12) is uniform in all mutual remote-source geometry, including collisions.

For \(B=u+\Lambda_s\), all occurrences outside \(u+\Lambda_D\), and \(1\le s\le D/2\), the inner boundary has at most \(C(1+s)^2\) vertices and every bridge distance is at least \(D-s\). We obtain
\[
\boxed{
e_u\le C_\kappa\binom r2
 (1+s)^2(D-s)^{-\kappa}.
}
\tag{OA14}
\]
This retains at most two powers of the source order before the relative-multiplicity factor in (OA9).

## 4. Apply the bound to the actual annular reciprocal

Fix a root \(u\), translate a deterministic family of annuli by \(u\), and write
\[
\mathcal A_j=u+(\Lambda_{2R_j}\setminus\Lambda_{R_j}),\qquad
V_j=\sum_{v\in\mathcal A_j}G_{uv},\qquad
\ell_j(v)=G_{uv}/V_j .
\]
The annuli and buffers below are chosen independently of the source list. Suppose every occurrence lies outside \(u+\Lambda_D\). For each \(j\), choose an integer \(s_j\) with
\[
2R_j<s_j\le D/2,\qquad B_j=u+\Lambda_{s_j}.
\tag{OA15}
\]
Set
\[
\eta_j=
\sup_{\substack{v\in\mathcal A_j\\p\notin u+\Lambda_D}}
\left|\frac{G_{vp}}{G_{up}}-1\right|.
\]
The audited microscopic relative-gradient estimate, telescoped along a path of length \(O(R_j)\) whose distance from \(p\) is at least \(D/2\), gives
\[
\eta_j\le \exp(C_\kappa R_jD^{-\kappa})-1
\le C'_\kappa R_jD^{-\kappa}
\tag{OA16}
\]
when \(C_\kappa R_jD^{-\kappa}\) is sufficiently small. We impose \(\eta_j\le1/2\). In the native geometry \(R_j\le M/2\), the existing smallness of \(C_\kappa MD^{-\kappa}\) ensures this after fixing its threshold.

Use the actual exterior modulus from peer odd-source transport:
\[
\mathfrak m_h(s)=
\sup_{\substack{x,x'\in\Lambda_h\\p\notin\Lambda_s}}
\operatorname{TV}\left(
\mu_{xp}|_{E\setminus E(\Lambda_s)},\
\mu_{x'p}|_{E\setminus E(\Lambda_s)}\right),
\qquad s>h.
\tag{OA17}
\]
This is a single-current modulus. For each fixed \(h\), the critical Panis exterior theorem gives \(\mathfrak m_h(s)\to0\) as \(s\to\infty\), with the one-edge window adjustment required to keep crossing edges. No uniform rate for increasing \(h\) is assumed.

For \(v\in\mathcal A_j\), every discrepancy in (OA9) is at most \(\mathfrak m_{2R_j}(s_j)\). Define the actual spin annular reciprocal
\[
d_j(\mathbf p)=
\frac{F_u}{\sum_{v\in\mathcal A_j}\ell_j(v)F_v}.
\tag{OA18}
\]
This is exactly the native \(d_j\), computed from the parity source set \(A(\mathbf p)\). The occurrence-level computation changes neither correlation nor annular weight. If every \(F_u/F_v\le1+B_j^*\), then the denominator in (OA18) is at least \(F_u/(1+B_j^*)\), giving \((d_j-1)_+\le B_j^*\). Combining (OA9) and (OA14) yields
\[
\boxed{
(d_j(\mathbf p)-1)_+
\le
C_\kappa r\left[\mathfrak m_{2R_j}(s_j)+\eta_j\right]
+C_\kappa r\binom r2(1+s_j)^2(D-s_j)^{-\kappa}.
}
\tag{OA19}
\]
All constants are independent of the list length and of the mutual positions of its occurrences.

For the native selected annular family, put
\[
w_j=\frac{2(L-j)}{L^2}\quad(1\le j<L),\qquad
\mathcal D_{A(\mathbf p)-u}
=\sum_{j<L}w_j(d_j(\mathbf p)-1)_+ .
\tag{OA20}
\]
Equation (OA19) bounds the source-specific positive part before its source sum. It does not move the positive part outside a Taylor average and does not replace the average of reciprocals by a reciprocal of the full averaged profile. The annular estimate itself needs only the displayed deterministic geometry; regularity is needed when this deficit is inserted in the earlier AD36 local-current budget.

## 5. Complete \(H\)-normalized Taylor average

Retain the exact native Gaussian variance normalization
\[
f_N(x)=\frac{e^{-|x|^2/(2N^2)}}{\sqrt{V_N}},\qquad
\langle(f_N\cdot\sigma)^2\rangle=1,\qquad
H_{N,u}(z)=\langle\sigma_u\sinh(zf_N\cdot\sigma)\rangle
\]
for all real \(N\ge1\), \(0<z\le Z\). The complete odd occurrence law is
\[
q_{N,u}^z(r,\mathbf p)
=\frac{z^r}{r!\,H_{N,u}(z)}
\left(\prod_{i=1}^rf_N(p_i)\right)
g_{\{u\}\triangle A(\mathbf p)}
\quad(r\ge1\text{ odd}).
\tag{OA21}
\]
Let \(\mathsf F_D\) mean that every occurrence lies outside \(u+\Lambda_D\). As in native AD35, define
\[
\overline{\mathcal D}_{N,u}^z(D)
=\sum_{\substack{r\ {\rm odd}\\\mathbf p:\mathsf F_D}}
q_{N,u}^z(r,\mathbf p)\,
\mathcal D_{A(\mathbf p)-u}.
\tag{OA22}
\]
There is no division by \(q(\mathsf F_D)\).

For completeness, one-mark pairing and the linear lower term give, with \(\ell_N=Gf_N\),
\[
\langle\sigma_u(f_N\cdot\sigma)^{2j+1}\rangle
\le(2j+1)!!\,\ell_N(u),\qquad
H_{N,u}(z)\ge z\ell_N(u)>0.
\]
Consequently the exact factorial ratio implies
\[
q_{N,u}^z(r=2j+1)\le\frac{(z^2/2)^j}{j!},
\qquad
E_q r^p\le
\sum_{j\ge0}(2j+1)^p\frac{(Z^2/2)^j}{j!}
=:C_{p,Z}<\infty .
\tag{OA23}
\]
These bounds include all occurrence collisions and are uniform in \(N,u\). In particular, \(E_q r\) and \(E_q[r\binom r2]\) are uniformly bounded. Positivity permits restriction to \(\mathsf F_D\) at no extra cost.

Average (OA19) term by term with the weights in (OA20). Tonelli and (OA23) prove the complete all-order consequence:
\[
\boxed{
\overline{\mathcal D}_{N,u}^z(D)
\le C_{Z,\kappa}
\sum_{j<L}w_j\left[
\mathfrak m_{2R_j}(s_j)
+\eta_j
+(1+s_j)^2(D-s_j)^{-\kappa}
\right].
}
\tag{OA24}
\]
This is a bound for the actual nonlinear deficit AD35, with its original \(H_{N,u}\) denominator. It requires no truncation in \(r\), no rare-event normalization, and no enumeration over all even subsets of the remote occurrence list. The full source-order moment absorbs the polynomial cost displayed in (OA19).

For a geometrically separated family, \(R_{j+1}\ge C_{\rm sep}R_j\), \(R_L\le M/2\), and buffers \(s_j\asymp R_j\), one has
\[
\sum_{j<L}w_j(1+s_j)^2\le C(1+M)^2/L^2,\qquad
\sum_{j<L}w_j\eta_j\le C_\kappa MD^{-\kappa}/L^2.
\tag{OA25}
\]
For \(L=1\), the deficit and both sums are empty and equal zero. For \(L\ge2\), (OA25) follows by summing \((L-j)C_{\rm sep}^{-2(L-j)}\) or \((L-j)C_{\rm sep}^{-(L-j)}\), respectively. Thus this proportional-buffer choice retains the boundary-area improvement of the deleted-domain and three-port budgets. It does not guarantee that the pair moduli \(\mathfrak m_{2R_j}(s_j)\) are small.

If all buffers are enlarged to one common \(s\), their area contribution in (OA24) is instead at most \(C(1+s)^2(D-s)^{-\kappa}\), since \(\sum_{j<L}w_j=(L-1)/L\). One cannot attach the earlier \(L^{-2}\) area gain to that enlarged common buffer. The scale cost of the pair exterior theorem therefore remains visible.

## 6. Critical passage and the precise remaining issue

Every source identity through (OA12) is first proved on a finite connected graph. Fix the occurrence list, roots and window and exhaust free boxes before varying any of them. Finite-source spin correlations converge to their positive critical free limits. Components meeting a fixed finite family of labels are almost surely finite under the relevant two-current laws. First test the switching identity against a bounded cylinder function of the original integer total, and truncate the marked components to a finite family of finite vertex sets, including their zero crossing counts. This passes the identity to all bounded total-current cylinder tests. The source-order counts are bounded at a fixed list, so the resulting measures have finite mass. Uniqueness on the cylinder sigma algebra and the monotone-class theorem then extend equality to every bounded original-total test. This does not assert finite-volume convergence of an arbitrary nonlocal test from weak convergence alone. The inverse-tilt and TV calculations are performed directly on those limiting full measures.

This order is especially relevant for (OA17): no inequality of the form “limsup of finite-volume exterior TV is bounded by infinite-volume exterior TV” is used. The actual infinite-volume pair theorem is applied only after (OA3) has been established there. The bridge estimate and GKS then give (OA14) in the prescribed state.

At fixed \(N,z\), one can first truncate \(f_N\) in \(\ell^1\), retaining its original \(V_N^{-1/2}\), and take volume exhaustion at that cutoff. The truncated source variance is at most one, so the factorial majorants above hold uniformly before cutoff removal. Positive Taylor mass convergence, followed by (OA23), removes the source cutoff and every order cutoff. Only after these fixed-parameter limits are \(N,D,R_j,s_j\) varied. This argument supplies no theorem about one current with a simultaneously growing infinite source set.

The earlier AD36 can now retain (OA24) in place of its unknown positive deficit. This is a concrete all-order extension of the exterior annealed mechanism. The pair-current exterior modulus is the remaining input in that application. The qualitative statement for each fixed inner box does not give its decay along the growing annuli required for a claimed polynomial rate.

The signed radial question is separate and more demanding. In companion RP20 it is
\[
\operatorname{Cov}_{\Pi_{N,z}}
\left(
\frac{|u|^2}{N^2}-\frac12\partial_{\log N}\log V_N,\
\left(1-\frac1{\widehat K_{u,s}}\right)\mathbf1_{\mathsf F_{u,d}}
\right).
\]
The first factor is centered exactly under the pair-position marginal; it is not a bounded local current test. Neither the annular positive-deficit estimate nor the complete odd local marginal comparison controls this macroscopic source-position covariance or its signed logarithmic primitive. This note does not restate AD41 as a new cancellation theorem.

All calculations were analytical. No mathematical executable, count truncation, graph enumeration, simulation or numerical extrapolation was run. Only scratch drafts and metadata were written; no canonical or peer files were modified. Root fully read the first freeze and independently reconstructed OA1–OA25, including the relative-multiplicity factor, occurrence collisions, original \(H\) normalization and geometric weights, and found no mathematical defect. The cylinder-test and monotone-class precision requested in that review is explicit above. Its written review will be recorded separately.
